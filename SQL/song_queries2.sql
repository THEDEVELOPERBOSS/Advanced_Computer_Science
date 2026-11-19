SELECT * FROM Songs WHERE Length > 220;
SELECT AVG(Length) FROM Songs WHERE GENRE = 'Rock';
SELECT min(Cost) FROM Songs;
SELECT max(Cost) FROM Songs;
SELECT SUM(Cost) AS 'Cost for all Songs' FROM Songs;