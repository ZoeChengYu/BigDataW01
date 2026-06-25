-- 如果擁有創建資料庫權限的話，例如以 root 登入，請用下列指令：
-- CREATE DATABASE IF NOT EXISTS mydb;  -- 針對 OneCompiler 沙盒環境進行相容性註解
-- SHOW DATABASES;  -- 針對 OneCompiler 沙盒環境進行相容性註解
-- USE mydb;  -- 針對 OneCompiler 沙盒環境進行相容性註解
-- 如果沒有創建資料庫權限的話，請改用 test 資料庫：
-- USE test;  -- 針對 OneCompiler 沙盒環境進行相容性註解
-- SHOW TABLES;  -- 針對 OneCompiler 沙盒環境進行相容性註解
create table playerinfo ( id INT AUTO_INCREMENT, name VARCHAR(30), xpos INT, ypos INT, exp INT, PRIMARY KEY (id) ) charset=utf8;
describe playerinfo;
ALTER TABLE playerinfo MODIFY xpos int after ypos;
desc playerinfo;
ALTER TABLE playerinfo MODIFY ypos int after xpos;
desc playerinfo;
INSERT INTO playerinfo VALUES (NULL, '韓德森', 14, 35, 1431);
select * from playerinfo;
-- 依指表格欄位順序來插入資料:
INSERT INTO playerinfo VALUES (NULL, '史密斯', 21, 86, 4563), (NULL, '王貝克', 10, 5, 231);
-- 以指定不同欄位順序的方式來插入資料:
INSERT INTO playerinfo (id, name, exp, xpos, ypos) VALUES (NULL, '魏斯特', 5400, 73, 13);
select * from playerinfo;
select name, exp from playerinfo;
select exp, name from playerinfo;
select exp AS `經驗值`, name AS `姓名` from playerinfo;
select * from playerinfo where exp>1000;
select id, name from playerinfo where ypos=86;
select name, id, xpos, ypos from playerinfo where name='王貝克';
select * from playerinfo where name like '王%';
select * from playerinfo where name like '%斯%';
select * from playerinfo where name like '%斯';
select * from playerinfo where name like '%斯%' AND exp>2000;
ALTER TABLE playerinfo ADD lastlogin TIMESTAMP;
DESCRIBE playerinfo;
ALTER TABLE playerinfo MODIFY name VARCHAR(50);
DESCRIBE playerinfo;
SELECT * FROM playerinfo;
UPDATE playerinfo SET lastlogin = NULL WHERE name = "韓德森";
SELECT * FROM playerinfo;
UPDATE playerinfo SET lastlogin = "20190630140350" WHERE name = '史密斯';
SELECT * FROM playerinfo;
UPDATE playerinfo SET lastlogin = "20200517185045" WHERE id >= 3;
SELECT * FROM playerinfo;
CREATE TABLE backup LIKE playerinfo;
INSERT backup SELECT * from playerinfo;
-- SHOW TABLES;  -- 針對 OneCompiler 沙盒環境進行相容性註解
SELECT * FROM backup;
UPDATE playerinfo SET exp = 500 WHERE xpos>=10 AND xpos<20;
SELECT * FROM playerinfo;
SELECT * FROM playerinfo ORDER BY name;
SELECT * FROM playerinfo ORDER BY name DESC;
SELECT * FROM playerinfo ORDER BY exp, xpos;
SELECT * FROM playerinfo ORDER BY exp DESC, xpos;
SELECT * FROM playerinfo ORDER BY exp DESC, xpos DESC;
SELECT @maxid:=MAX(id) FROM playerinfo;
SELECT * FROM playerinfo WHERE id=@maxid;
SELECT @lastlogin:=MAX(lastlogin) FROM playerinfo;
SELECT * FROM playerinfo WHERE lastlogin=@lastlogin;
SELECT * FROM playerinfo LIMIT 2;
DELETE FROM playerinfo WHERE name='韓德森';
SELECT * FROM playerinfo;
DELETE FROM playerinfo WHERE id=3;
SELECT * FROM playerinfo;
DELETE FROM playerinfo;
SELECT * FROM playerinfo;
show tables;
INSERT INTO playerinfo VALUES (NULL, 'Rich Wang', 30, 40, 500, "20200517190305");
SELECT * FROM playerinfo;
INSERT INTO playerinfo (id, name, xpos, ypos) VALUES (NULL, '王小吉', 30, 40);
SELECT * FROM playerinfo;
ALTER TABLE playerinfo CHANGE exp expValue INT;
SELECT * FROM playerinfo;
ALTER TABLE playerinfo DROP COLUMN expValue;
select * from playerinfo;
ALTER TABLE playerinfo DROP COLUMN xpos;
SELECT * FROM playerinfo;
ALTER TABLE playerinfo ADD COLUMN xpos int AFTER name;
SELECT * FROM playerinfo;
DROP TABLE playerinfo;
-- SHOW TABLES;  -- 針對 OneCompiler 沙盒環境進行相容性註解
ALTER TABLE backup RENAME TO playerinfo;
show tables;
DROP TABLE playerinfo;
-- SHOW TABLES;  -- 針對 OneCompiler 沙盒環境進行相容性註解
-- DROP DATABASE mydb;  -- 針對 OneCompiler 沙盒環境進行相容性註解
-- SHOW DATABASES;  -- 針對 OneCompiler 沙盒環境進行相容性註解
