l_creation_merged = [
    """
    CREATE TABLE  IF NOT EXISTS coltivation(
    coltivation_id INT AUTO_INCREMENT  PRIMARY KEY,
    ico_number VARCHAR(50),
    harvest_year YEAR,
    grading_date DATE,
    variety VARCHAR(30),
    aroma FLOAT,
    flavour FLOAT,
    aftertaste FLOAT,
    acidity FLOAT,
    body FLOAT,
    balance FLOAT,
    uniformity FLOAT,
    color VARCHAR(40),
    moisture FLOAT,
    sweetness FLOAT,
    score FLOAT,
    certification_body VARCHAR(256),
    certification_address VARCHAR(256),
    certification_contact VARCHAR(256),
    mean_altitude FLOAT,
    specie_id INT,
    owner_id INT,
    farm_id INT,
    mill_id INT,
    partner_id INT,
    company_id INT,
    producer_id INT,
    region_id INT,
    method_id INT
    );
    """,
    """
    CREATE TABLE  IF NOT EXISTS specie(
    specie_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(30)
    );
    """,
    """
    CREATE TABLE  IF NOT EXISTS owner(
    owner_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(256)
    );
    """,
    """
    CREATE TABLE  IF NOT EXISTS farm(
    farm_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(256)
    );
    """,
    """
    CREATE TABLE  IF NOT EXISTS mill(
    mill_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(256)
    );
    """,
    """
    CREATE TABLE  IF NOT EXISTS partner(
    partner_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(256)
    );
    """,
    """
    CREATE TABLE  IF NOT EXISTS company(
    company_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(256)
    );
    """,
    """
    CREATE TABLE  IF NOT EXISTS producer(
    producer_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(256)
    );
    """,
    """
    CREATE TABLE  IF NOT EXISTS region(
    region_id INT AUTO_INCREMENT,
    name VARCHAR(256),
    country_id INT,
    PRIMARY KEY (region_id, country_id)
    );
    """,
    """
    CREATE TABLE  IF NOT EXISTS method(
    method_id INT AUTO_INCREMENT PRIMARY KEY,
    description VARCHAR(256)
    );
    """
]

l_constraints_merged = [
    """
    ALTER TABLE coltivation
    ADD CONSTRAINT fk_specie
    FOREIGN KEY (specie_id) REFERENCES specie(specie_id)
    """,
    """
    ALTER TABLE coltivation
    ADD CONSTRAINT fk_owner
    FOREIGN KEY (owner_id) REFERENCES owner(owner_id)
    """,
    """
    ALTER TABLE coltivation
    ADD CONSTRAINT fk_farm
    FOREIGN KEY (farm_id) REFERENCES farm(farm_id)
    """,
    """
    ALTER TABLE coltivation
    ADD CONSTRAINT fk_mill
    FOREIGN KEY (mill_id) REFERENCES mill(mill_id)
    """,
    """
    ALTER TABLE coltivation
    ADD CONSTRAINT fk_partner
    FOREIGN KEY (partner_id) REFERENCES partner(partner_id)
    """,
    """
    ALTER TABLE coltivation
    ADD CONSTRAINT fk_company
    FOREIGN KEY (company_id) REFERENCES company(company_id)
    """,
    """
    ALTER TABLE coltivation
    ADD CONSTRAINT fk_prod
    FOREIGN KEY (producer_id) REFERENCES producer(producer_id)
    """,
    """
    ALTER TABLE coltivation
    ADD CONSTRAINT fk_region
    FOREIGN KEY (region_id) REFERENCES region(region_id)
    """,
    """
    ALTER TABLE coltivation
    ADD CONSTRAINT fk_method
    FOREIGN KEY (method_id) REFERENCES method(method_id)
    """,
    """
    ALTER  TABLE region
    ADD CONSTRAINT fk_country
    FOREIGN KEY (country_id) REFERENCES country(country_id)
    """
]
