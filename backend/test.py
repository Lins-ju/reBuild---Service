from database import NonRelationalPy
import json

NonRelationalPy.config.CURRENT_DB_NAME = "test_1"
NonRelationalPy.config.CURRENT_PRT_NAME = "p_test_1"

data_to_save_in_json = {
    "data_key_1" : "data_value_1",
    "data_key_2" : "data_value_2",
}

NonRelationalPy.create_database()
NonRelationalPy.create_partition("Auth")
NonRelationalPy.create_object("new_id", data_to_save_in_json)
NonRelationalPy.get_object("new_id")
NonRelationalPy.update_object("new_id", data_to_save_in_json)

input("Waiting press to delete object...")
NonRelationalPy.remove_object("new_id")

input("Waiting press to delete database...")

NonRelationalPy.delete_database()