l_creation = [
    """
    CREATE TABLE country (
    country_ID INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(50)
    );
    """,
    """
    CREATE TABLE roaster (
    roaster_ID INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(50),
    roaster_country_ID INT
    );
    """,
    """
    CREATE TABLE review (
    review_ID INT AUTO_INCREMENT PRIMARY KEY,
    testo TEXT,
    date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    coffee_ID INT,
    user_ID INT
    );
    """,
    """
    CREATE TABLE coffee (
    coffee_ID INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(256),
    price_100g_USD DECIMAL(10,2),
    rating INT(3),
    roaster_ID INT,
    beans_country_ID INT,
    roast_ID INT
    );
    """,
    """
    CREATE TABLE utente (
    user_ID INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) UNIQUE,
    password VARCHAR(256),
    email VARCHAR(50),
    birthday DATE,
    gender VARCHAR(1),
    registration_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    """,
    """
    CREATE TABLE roast (
    roast_ID INT PRIMARY KEY,
    name VARCHAR(50)
    );
    """
]

l_alter = [
    """
    ALTER TABLE roaster
    ADD FOREIGN KEY (roaster_country_ID)
    REFERENCES country(country_ID)
    """,
    """
    ALTER TABLE coffee
    ADD FOREIGN KEY (roaster_ID)
    REFERENCES roaster(roaster_ID)
    """,
    """
    ALTER TABLE coffee
    ADD FOREIGN KEY (beans_country_ID)
    REFERENCES country(country_ID)
    """,
    """
    ALTER TABLE coffee
    ADD FOREIGN KEY (roast_ID)
    REFERENCES roast(roast_ID)
    """,
    """
    ALTER TABLE review
    ADD FOREIGN KEY (coffee_ID)
    REFERENCES coffee(coffee_ID)
    """,
    """
    ALTER TABLE review
    ADD FOREIGN KEY (user_ID)
    REFERENCES utente(user_ID)
    """
]