import mysql.connector
from mysql.connector import Error
from mysql.connector import ProgrammingError
import hashlib


def create_sql_connection(host_name: str = "localhost", user_name: str = "root", /,
                          *, user_password: str = "", db_name: str = None):
    """
    Attempt to create a server connection to a database;
    :param db_name: name of the specific database;
                    default: None, if None the connection will be established with the whole server;
    :param host_name: name of  the host;
    :param user_name: name of the user;
    :param user_password: password for the user;
    :return: mysql.connector.connect() object.
    """
    connection = None
    if db_name is None:
        try:
            connection = mysql.connector.connect(
                host=host_name,
                user=user_name,
                passwd=user_password
            )
            print("MySQL Database connection successful.")
        except Error as err:
            print(f"Error: '{err}'")

        return connection
    else:
        try:
            connection = mysql.connector.connect(
                host=host_name,
                user=user_name,
                passwd=user_password,
                database=db_name
            )
            print(f"MySQL Database '{db_name}' connection successful.")
        except Error as err:
            print(f"Error: '{err}'")

        return connection


def create_database(connection, name: str, /, *, drop_duplicate=False):
    """
    Attempt to create a database with the given name;
    :param drop_duplicate: default: False, if True, will drop the old database if it already exists;
    :param connection: mysql.connection.connect() object;
    :param name: name of the new database;
    :return: no return.
    """
    cursor = connection.cursor()
    try:
        query = f"CREATE DATABASE {name}"
        cursor.execute(query)
        print("Database created successfully")
    except mysql.connector.errors.DatabaseError as err1:
        if drop_duplicate:
            cursor.execute(f"DROP DATABASE {name}")
            query = f"CREATE DATABASE {name}"
            cursor.execute(query)
            print(f"Database '{name}' has been re-created successfully.")
        else:
            print(f"Error: '{err1}'")
    except Error as err:
        print(f"Error: '{err}'")


def execute_query(connection, query: str | list[str] | tuple[str],
                  return_index=False, to_screen=False, commit=True, val=()):
    """
    Attempt to execute a given SQL query;
    :param val: tuple of values;
    :param commit: default: True, if False, will not commit the query;
    :param to_screen: default: False, if True, will print "Query executed successfully!";
    :param return_index: default: False, if True, will return the last inserted auto_increment id;
    :param connection: mysql.connection.connect() object;
    :param query: SQL query, or list or tuple of SQL queries;
    :return: no return.
    """
    cursor = connection.cursor()
    if type(query) is str:
        try:
            if val:
                cursor.execute(query, val)
            else:
                cursor.execute(query)
            i = cursor.lastrowid
            if commit:
                connection.commit()
            if to_screen:
                print("Query executed successfully!")
            if return_index:
                return i
        except Error as err:
            print(f"Error: '{err}'")
            # print(query, val)
    else:
        for q in query:
            try:
                cursor.execute(q)
                if commit:
                    connection.commit()
                if to_screen:
                    print("Query executed successfully!")
            except ProgrammingError as e:
                print(q)
                print(e)
            except TypeError as e:
                print(f"Error: '{e}'")


def read_query(connection, query: str, val=None, *, dictionary=False, named_tuple=False, onerow=False):
    """
    Attempt to read the resultset of a given query;
    :param named_tuple: default: False, if True, the result will be returned as named tuples;
    :param dictionary: default: False, if True, the result will be returned as dictionary;
    :param connection: mysql.connection.connect() object;
    :param query: SQL query;
    :return: resultset, cursor.fetchall() object.
    """
    cursor = connection.cursor(dictionary=dictionary, named_tuple=named_tuple)
    result = None
    try:
        if val:
            cursor.execute(query, val)
        else:
            cursor.execute(query)
        if onerow:
            result = cursor.fetchone()
        else:
            result = cursor.fetchall()
        return result
    except Error as err:
        print(f"Error: '{err}'")


def execute_many_query(connection, query, values, to_screen=False, commit=True):
    """
    Attempt to execute a query with a list of values;
    :param connection: connection: mysql.connection.connect() object;
    :param query: SQL query;
    :param values: list  of tuples;
    :return: no return.
    """
    cursor = connection.cursor()
    try:
        cursor.executemany(query, values)
        if commit:
            connection.commit()
        if to_screen:
            print("Query successful")
    except ValueError as e:
        print(e)
    except Error as err:
        print(f"Error: '{err}'")
        print(query)
        for elem in values:
            print(elem)


def nascondi_password(password_originale: str):
    # Create a new sha256 hash object
    hash_object = hashlib.sha256()

    # Update the hash object with the bytes of the password
    hash_object.update(password_originale.encode())

    # Get the hexadecimal representation of the hash
    hashed_password = hash_object.hexdigest()
    return hashed_password



