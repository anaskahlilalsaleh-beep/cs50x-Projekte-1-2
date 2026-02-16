import os
from datetime import datetime
from cs50 import SQL
from flask import Flask, flash, redirect, render_template, request, session
from flask_session import Session
from werkzeug.security import check_password_hash, generate_password_hash

from helpers import apology, login_required, lookup, usd

# Configure application
app = Flask(__name__)


# Custom filter
app.jinja_env.filters["usd"] = usd

# Configure session to use filesystem (instead of signed cookies)
app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
Session(app)

# Configure CS50 Library to use SQLite database
db = SQL("sqlite:///finance.db")


@app.after_request
def after_request(response):
    """Ensure responses aren't cached"""
    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
    response.headers["Expires"] = 0
    response.headers["Pragma"] = "no-cache"
    return response


@app.route("/")
@login_required
def index():
    """Show portfolio of stocks"""
    username = db.execute("select username from users where id=?",
                          session["user_id"])[0]['username']
    cash = db.execute("select cash from users where id=?", session["user_id"])
    symbols = db.execute(
        " select csymbol, sum (oprice) as total_oprice, sum(stocks) as total_stocks from transactions  where user_id = ? group by csymbol having total_stocks > 0 ;", session["user_id"])
    companies = []
    totalamount = 0
    for company in symbols:
        result = lookup(company['csymbol'])
        if result != None:
            result['total_oprice'] = company['total_oprice']
            result['total_stocks'] = company['total_stocks']
            result['total'] = result['price'] * company['total_stocks']
            totalamount += result['total']
            companies.append(result)
    cash_float = cash[0]['cash']
    totalamount = totalamount + cash[0]['cash']
    return render_template("index.html", c=cash_float, username=username, companies=companies, totalamount=totalamount)


@app.route("/buy", methods=["GET", "POST"])
@login_required
def buy():
    """Buy shares of stock"""
    symbol = request.form.get("symbol")
    stocks = request.form.get("shares")
    id = session["user_id"]
    cash = db.execute("select cash from users where id = ?", id)

    if request.method == "POST":
        if lookup(symbol) == None:
            return apology("Company symbol not found", 400)
        # elif symbol != None:
        stock = lookup(symbol)

        if not stocks or stocks.isnumeric() < 1:
            return apology("Please choose the stock number you wish to buy!", 400)
        price = stock['price'] * int(stocks)
        # cashs = cash['cash']
        if price > cash[0]['cash']:
            return apology("you don't have enough money", 400)
        else:
            now_cash = cash[0]['cash'] - price
            current_time = datetime.now()
            db.execute("insert into history (user_id, symbol, stocks, price, status, time) values (?, ?, ?, ?, ?, ?)",
                       session["user_id"], stock['symbol'], stocks, price*-1, 'BUY', current_time)
            db.execute("update users set cash = ? where id = ?", now_cash, id)
            db.execute("insert into transactions (user_id, csymbol, stocks, oprice) values (?, ?, ?, ?)",
                       id, symbol.upper(), stocks, price)
            return redirect('/')
            # return render_template("buys.html", symbol=stock['symbol'], companyname=stock['name'], currentprice=stock['price'], stocks=stocks, latestPrice=price)

    elif request.method == 'GET':
        return render_template("buy.html")


@app.route("/history")
@login_required
def history():
    """Show history of transactions"""
    history = db.execute("select * from history where user_id = ?", session['user_id'])
    cash = db.execute("select cash from users where id = ?", session['user_id'])
    c = cash[0]['cash']
    return render_template("history.html", histories=history, c=c)


@app.route("/login", methods=["GET", "POST"])
def login():
    """Log user in"""

    # Forget any user_id
    session.clear()

    # User reached route via POST (as by submitting a form via POST)
    if request.method == "POST":
        # Ensure username was submitted
        if not request.form.get("username"):
            return apology("must provide username", 403)

        # Ensure password was submitted
        elif not request.form.get("password"):
            return apology("must provide password", 403)

        # Query database for username
        rows = db.execute(
            "SELECT * FROM users WHERE username = ?", request.form.get("username")
        )

        # Ensure username exists and password is correct
        if len(rows) != 1:
            return apology("invalid username", 403)

        if not check_password_hash(
            rows[0]["hash"], request.form.get("password")
        ):
            return apology("invalid password", 403)

        # Remember which user has logged in
        session["user_id"] = rows[0]["id"]

        # Redirect user to home page
        return redirect("/")

    # User reached route via GET (as by clicking a link or via redirect)
    else:
        return render_template("login.html")


@app.route("/logout")
def logout():
    """Log user out"""

    # Forget any user_id
    session.clear()

    # Redirect user to login form
    return redirect("/")


@app.route("/quote", methods=["GET", "POST"])
@login_required
def quote():
    """Get stock quote."""
    symbol = request.form.get("symbol")

    if request.method == "POST":
        if lookup(symbol) == None:
            return apology("Company symbol not found", 400)
        else:
            stock = lookup(symbol)
            return render_template("quoted.html", symbol=stock['symbol'], companyname=stock['name'], latestPrice=stock['price'])
    elif request.method == 'GET':
        return render_template("quote.html")


@app.route("/register", methods=["GET", "POST"])
def register():
    """Register user"""
    username = request.form.get("username")
    password = request.form.get("password")
    usernames = db.execute("select username from users")

    names = list()
    for name in usernames:
        names.append(name['username'])

    if request.method == "POST":
        # Ensure username was submitted
        if not request.form.get("username"):
            return apology("must provide username", 400)
        elif username in names:
            return apology("Username cannot be used. Please choose another username.", 400)

        # Ensure password was submitted
        elif not password or not request.form.get("confirmation"):
            return apology("must provide password", 400)
        elif request.form.get("password") != request.form.get("confirmation"):
            return apology("The passwords you entered do not match.", 400)
        else:
            db.execute("insert into users (username, hash) values (?, ?)",
                       username, generate_password_hash(password))
            session["user_id"] = db.execute(
                "select id from users where username = ?", username)[0]["id"]
            return redirect("/")

    elif request.method == "GET":
        return render_template("register.html")


@app.route("/sell", methods=["GET", "POST"])
@login_required
def sell():
    """Sell shares of stock"""
    username = db.execute("select username from users where id=?",
                          session["user_id"])[0]['username']
    cash = db.execute("select cash from users where id=?", session["user_id"])
    symbols = db.execute(
        " select id, csymbol, sum (oprice) as total_oprice, sum(stocks) as total_stocks from transactions  where user_id = ? group by csymbol having total_stocks > 0 ;", session["user_id"])
    companies = []
    totalamount = 0
    if request.method == 'GET':
        for company in symbols:
            result = lookup(company['csymbol'])
            if result != None:
                result['total_oprice'] = company['total_oprice']
                result['total_stocks'] = company['total_stocks']
                result['total'] = result['price'] * company['total_stocks']
                result['id'] = company['id']
                totalamount += result['total']
                companies.append(result)
        cash_float = f"{float(cash[0]['cash']):,.2f}$"
        totalamount = totalamount + cash[0]['cash']
        return render_template("sell.html", c=cash_float, username=username, companies=companies, totalamount=totalamount)
    elif request.method == "POST":

        stocks = request.form.get("shares")

        if not stocks or stocks.isnumeric() == False:
            return apology("Please choose the stock number you wish to Sell!", 400)
        stocks = int(stocks)
        if stocks < 1:
            return apology("Please choose the stock number you wish to Sell!", 400)
        sid = request.form.get("symbol")
        if not sid:
            return apology("Please select the symbol of the company you wish to sell from!", 400)
        symbol = db.execute(
            "select id, csymbol, sum (oprice) as total_oprice, sum(stocks) as total_stocks from transactions  where csymbol = ? group by csymbol having total_stocks > 0 ;", sid)
        if stocks > int(symbol[0]['total_stocks']):
            return apology("The number of shares you want to sell is greater than the number you own!", 400)
        result = lookup(symbol[0]['csymbol'])
        if stocks > 0:
            now_cash = (result['price'] * stocks) + int(cash[0]['cash'])
            prices = result['price'] * stocks
            now_s = int(symbol[0]['total_stocks']) - stocks
            if now_s < 1:
                db.execute("delete from transactions where id = ?", int(symbol[0]['id']))
                db.execute("update users set cash = ? where id = ?",
                           now_cash, session["user_id"])
                current_time = datetime.now()
                db.execute("insert into history (user_id, symbol, stocks, price, status, time) values (?, ?, ?, ?, ?, ?)",
                           session["user_id"], symbol[0]['csymbol'], stocks, prices, 'SELL', current_time)
                # return render_template('sells.html')
                return redirect('/history')
            now_p = int(symbol[0]['total_oprice']) / int(symbol[0]['total_stocks'])
            now_r = int(symbol[0]['total_oprice']) - (now_p * stocks)

            db.execute("update transactions set stocks = ?, oprice = ? where id = ?",
                       now_s, now_r, int(symbol[0]['id']))
            db.execute("update users set cash = ? where id = ?", now_cash, session["user_id"])
            current_time = datetime.now()
            db.execute("insert into history (user_id, symbol, stocks, price, status, time) values (?, ?, ?, ?, ?, ?)",
                       session["user_id"], symbol[0]['csymbol'], stocks, prices, 'SELL', current_time)
            return redirect('/history')

# This code displays sales transactions next to each company. #sell.html
    # else:
    #     stocks = request.form.get("shares")
    #     stocks = int(stocks)
    #     sid = request.form.get("id")
    #     symbol = db.execute(
    #         " select id, csymbol, sum (oprice) as total_oprice, sum(stocks) as total_stocks from transactions  where id = ? group by csymbol having total_stocks > 0 ;", int(sid))
    #     result = lookup(symbol[0]['csymbol'])
    #     if request.method == "POST":
    #         if stocks == 0:
    #             return apology("Please choose the stock number you wish to Sell!", 403)
    #         elif stocks > int(symbol[0]['total_stocks']):
    #             return apology("The number of shares you want to sell is greater than the number you own!", 403)
    #         elif stocks > 0:
    #             now_cash = (result['price'] * stocks) + int(cash[0]['cash'])
    #             prices = result['price'] * stocks
    #             now_s = int(symbol[0]['total_stocks']) - stocks
    #             if now_s < 1:
    #                 db.execute("delete from transactions where id = ?", int(symbol[0]['id']))
    #                 db.execute("update users set cash = ? where id = ?",
    #                            now_cash, session["user_id"])
    #                 current_time = datetime.now()
    #                 db.execute("insert into history (user_id, symbol, stocks, price, status, time) values (?, ?, ?, ?, ?, ?)",
    #                            session["user_id"], symbol[0]['csymbol'], stocks, prices, 'SELL', current_time)
    #                 # return render_template('sells.html')
    #                 return redirect('/sell')
    #             now_p = int(symbol[0]['total_oprice']) / int(symbol[0]['total_stocks'])
    #             now_r = int(symbol[0]['total_oprice']) - (now_p * stocks)

    #             db.execute("update transactions set stocks = ?, oprice = ? where id = ?",
    #                        now_s, now_r, int(symbol[0]['id']))
    #             db.execute("update users set cash = ? where id = ?", now_cash, session["user_id"])
    #             current_time = datetime.now()
    #             db.execute("insert into history (user_id, symbol, stocks, price, status, time) values (?, ?, ?, ?, ?, ?)",
    #                        session["user_id"], symbol[0]['csymbol'], stocks, prices, 'SELL', current_time)
    #             return redirect('/sell')
