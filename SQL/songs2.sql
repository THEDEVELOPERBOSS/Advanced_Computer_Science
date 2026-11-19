DROP TABLE IF EXISTS Songs;
CREATE TABLE Songs(Band, Album, Title, Genre, Length, Cost);

INSERT INTO Songs (Band, Album, Title, Genre, Length, Cost)
VALUES ('Led Zeppelin', 'Led Zeppelin IV', 'Rock and Roll', 'Rock', 220, 0.99);

INSERT INTO Songs (Band, Album, Title, Genre, Length, Cost)
VALUES ('Led Zeppelin', 'Led Zeppelin II', 'Heartbreaker', 'Rock', 254, 0.99);

INSERT INTO Songs (Band, Album, Title, Genre, Length, Cost)
VALUES ('The Police', 'Synchronicity', 'Every Breath You Take', 'Pop', 253, 1.30);

INSERT INTO Songs (Band, Album, Title, Genre, Length, Cost)
VALUES ('Queen', 'Night at the Opera', 'Bohemian Rhapsody', 'Rock', 355, 1.50);

INSERT INTO Songs (Band, Album, Title, Genre, Length, Cost)
VALUES ('Queen', 'News of the World', 'We Will Rock You', 'Rock', 121, 1.30);

INSERT INTO Songs (Band, Album, Title, Genre, Length, Cost)
VALUES ('Queen', 'News of the World', 'We Are the Champions', 'Rock', 171, 1.30);

INSERT INTO Songs (Band, Album, Title, Genre, Length, Cost)
VALUES ('Survivor', 'Eye of the Tiger', 'Eye of the Tiger', 'Pop', 244, 0.75);

INSERT INTO Songs (Band, Album, Title, Genre, Length, Cost)
VALUES ('Carrie Underwood', 'Some Hearts', 'Inside Your Heaven', 'Pop', 225, 0.99);

INSERT INTO Songs (Band, Album, Title, Genre, Length, Cost)
VALUES ('Carrie Underwood', 'Blown Away', 'See You Again', 'Country', 247, 0.99);

INSERT INTO Songs (Band, Album, Title, Genre, Length, Cost)
VALUES ('Carrie Underwood', 'Greatest Hits', 'Something in the Water', 'Country', 225, 1.30);

SELECT * FROM Songs;
