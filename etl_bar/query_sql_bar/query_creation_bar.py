l_creation_table_bar = [
    """
    CREATE TABLE bar(
    bar_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    added TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    id_openstreetmap VARCHAR(50),
    longitude VARCHAR(50),
    latitude VARCHAR(50),
    comune_id INT    
    );
    """,
    """
    CREATE TABLE comune(
    comune_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(50),
    provincia_id INT
    );
    """,
    """
    CREATE TABLE provincia(
    provincia_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(50),
    regione_id INT
    );
    """
    ,
    """
    CREATE TABLE regione(
    regione_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(50)
    );
    """
]

l_constraints_bar = [
    """
    ALTER TABLE bar
    ADD CONSTRAINT fk_com
    FOREIGN KEY (comune_id) REFERENCES comune(comune_id);
    """,
    """
    ALTER TABLE comune
    ADD CONSTRAINT fk_prov
    FOREIGN KEY (provincia_id) REFERENCES provincia(provincia_id);
    """,
    """
    ALTER TABLE provincia
    ADD CONSTRAINT fk_reg
    FOREIGN KEY (regione_id) REFERENCES regione(regione_id);
    """
]
