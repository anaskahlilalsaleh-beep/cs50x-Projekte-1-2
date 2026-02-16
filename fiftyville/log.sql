-- Keep a log of any SQL queries you execute as you solve the mystery.

select * from crime_scene_reports where year = 2025 and month = 7 and day = 28 and street = 'Humphrey Street';
select * from interviews where year = 2025 and month = 7 and day = 28 and transcript like '%bakery%'; --

select * from bakery_security_logs where year = 2025 and month = 7 and day = 28 and hour = 10 and minute > 0 and minute < 35;

select * from bakery_security_logs where year = 2025 and month = 7 and day = 28 and hour >= 9 and hour <= 11;
select * from bakery_security_logs where year = 2025 and month = 7 and day = 28 and license_plate = '94KL13X' and activity = 'entrance';
select * from atm_transactions where year = 2025 and month = 7 and day = 28 and atm_location = 'Leggett Street';
select * from phone_calls where year = 2025 and month = 7 and day = 28 and duration <= 60;
select * from airports;
select * from flights where year = 2025 and month = 7 and day = 29 and  origin_airport_id = 8;
select * from passengers where flight_id = 36;

select * from bank_accounts where account_number = 28500762 or account_number = 28296815 or account_number = 76054385 or account_number = 49610011 or account_number = 16153065 or account_number = 25506511 or account_number = 81061156 or account_number = 26013199;

select * from people where id = 686048 or id = 514354 or id = 458378 or id = 395717 or id = 396669 or id = 467400 or id = 449774 or id = 438727;

select * from people where phone_number = '(375) 555-8161';
