DROP TABLE IF EXISTS Songs;
CREATE TABLE Songs(Band, Album, Title, Genre);

INSERT INTO Songs (Band, Album, Title, Genre)
VALUES ('Led Zeppelin', 'Led Zeppelin IV', 'Rock and Roll', 'Rock');

INSERT INTO Songs (Band, Album, Title, Genre)
VALUES ('Led Zeppelin', 'Led Zeppelin II', 'Heartbreaker', 'Rock');

INSERT INTO Songs (Band, Album, Title, Genre)
VALUES ('The Police', 'Synchronicity', 'Every Breath You Take', 'Pop');

INSERT INTO Songs (Band, Album, Title, Genre)
VALUES ('Queen', 'Night at the Opera', 'Bohemian Rhapsody', 'Rock');

INSERT INTO Songs (Band, Album, Title, Genre)
VALUES ('Queen', 'News of the World', 'We Will Rock You', 'Rock');

INSERT INTO Songs (Band, Album, Title, Genre)
VALUES ('Queen', 'News of the World', 'We Are the Champions', 'Rock');

INSERT INTO Songs (Band, Album, Title, Genre)
VALUES ('Survivor', 'Eye of the Tiger', 'Eye of the Tiger', 'Pop');

INSERT INTO Songs (Band, Album, Title, Genre)
VALUES ('Carrie Underwood', 'Some Hearts', 'Inside Your Heaven', 'Pop');

INSERT INTO Songs (Band, Album, Title, Genre)
VALUES ('Carrie Underwood', 'Blown Away', 'See You Again', 'Country');

INSERT INTO Songs (Band, Album, Title, Genre)
VALUES ('Carrie Underwood', 'Greatest Hits', 'Something in the Water', 'Country');

SELECT * FROM Songs;
