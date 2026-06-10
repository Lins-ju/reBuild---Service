from database import NonRelationalPy
import json

NonRelationalPy.config.CURRENT_DB_NAME = "test_1"
NonRelationalPy.config.CURRENT_PRT_NAME = "p_test_1"

data_to_save_in_json = {
    "data_key_1" : "data_value_1",
    "data_key_2" : "data_value_2",
}

data_to_update_in_json = {
    "data_key_1": "data_value_5",
    "data_key_3" : "data_value_3"
}

data_that_is_not_json = ['value_1', 'value_2']

user_dir_path = "new_id"
user_object_path = f"{user_dir_path}/new_id_USER"

NonRelationalPy.create_database()
NonRelationalPy.create_partition("Auth")
NonRelationalPy.create_dir(user_dir_path) # User Directory for better search
NonRelationalPy.create_object(user_object_path, data_to_save_in_json)
print(NonRelationalPy.get_object(user_object_path))
NonRelationalPy.update_object(user_object_path, data_to_update_in_json)
print(NonRelationalPy.get_object(user_object_path))

NonRelationalPy.update_object(user_object_path, data_that_is_not_json)

input("Waiting press to delete object...")
NonRelationalPy.remove_object(user_object_path)

input("Waiting press to delete all user data...")
NonRelationalPy.remove_all_user_data(user_dir_path)

input("Waiting press to delete database...")

NonRelationalPy.delete_database()