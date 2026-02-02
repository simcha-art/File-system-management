import os
from os import getcwd
from sys import exception


# שאלה 1

# print(os.getcwd())

# שאלה 2

# print(os.listdir())

# שאלה 3

# current_path = os.getcwd()
# os.chdir("../calculator")
# dirs = os.listdir()
# print(dirs)
# os.chdir(current_path)
# print(os.getcwd())

# שאלה 4

def print_all_dirs(path: str):
    dirs = os.listdir(path)
    if len(dirs) == 0:
        return

    cur_dirs = os.listdir(path)
    for i in range(len(cur_dirs)):
        cur_dir = str(cur_dirs[i])
        my_path = path + "/" + cur_dir
        if os.path.isdir(my_path):
            print_all_dirs(my_path)

    for i in range(len(dirs)):
        if os.path.isfile((path + "/" + dirs[i])):
            print(dirs[i])

# print_all_dirs("c:/users/User/Desktop/computers/כתיבה מקוצרת פייתון")


# שאלה 5

def print_py_files(path: str):
    dirs = os.listdir(path)
    if len(dirs) == 0:
        return

    cur_dirs = os.listdir(path)
    for i in range(len(cur_dirs)):
        cur_dir = str(cur_dirs[i])
        my_path = path + "/" + cur_dir
        if os.path.isdir(my_path):
            print_py_files(my_path)
    # print(os.listdir(path))
    for i in range(len(dirs)):
        if len(dirs[i]) > 4:
            if str(dirs[i]).endswith(".py"):
                print(dirs[i])
# print_py_files("c:/users/User/Desktop/computers/calculator")


# שאלה 6

def types_of_files(path: str) -> dict:
    types_dict = {}
    dirs = os.listdir(path)
    print(dirs)
    for d in dirs:
        d_path = path + "/" + d
        d, ext = os.path.splitext(d_path)
        if ext in types_dict:
            types_dict[ext] += 1
        elif ext != "":
            types_dict[ext] = 1
    return types_dict

# print(types_of_files("c:/Users/User/Desktop"))

# שאלה 7

def files_larger_than(path: str, bites: int) -> list:
    larger_files = []
    dirs = os.listdir(path)
    for d in dirs:
        d_path = path + "/" + d
        if os.path.isfile(d_path) and os.path.getsize(d_path) > bites:
            larger_files.append(d_path)
    return larger_files

# print(files_larger_than("c:/Users/User/Desktop", 5550))
# שאלה 8

def doubles(dir_path)->dict:
    dict_files = {}
    def double_req(dir_path):
        try:
            content = os.listdir(dir_path)
            dirs = [d for d in content if os.path.isdir(os.path.join(dir_path, d)) and d != ".git"]
            files = [file for file in content if os.path.isfile(os.path.join(dir_path, file)) and (file.endswith("py") or file.endswith("txt"))]
            for file in files:
                file_path = dir_path + "/" + file
                if file in dict_files:
                    if file_path not in dict_files[file]:
                        dict_files[file].append(file_path)
                else:
                    dict_files[file] = [file_path]

            if len(dirs) == 0:
                return
            for d in dirs:
                new_path = dir_path +"/" + d
                double_req(new_path)
            return dict_files



        except Exception as e:
            print(f"Error: {e}")

    dict_files = double_req(dir_path)
    dict_doubles = {}
    for file, paths in dict_files.items():
        if len(paths) > 1:
            dict_doubles[file] = paths
    return dict_doubles


#סתם בשביל עצמי. לא תרגיל


# def get_all_pdf_files(path = "C:/Users/User")-> list:
#     try:
#         dirs = os.listdir(path)
#
#         pdf_files = []
#         for i in range(len(dirs)):
#             if dirs[i].endswith(".pdf"):
#                 pdf_files.append(dirs[i])
#
#         for i in range(len(dirs)):
#             d_path = path + "/" + dirs[i]
#             if os.path.isdir(d_path):
#                 pdf_files += get_all_pdf_files(d_path)
#     except:
#         print(f"{path} failed")
#         return []
#
#     return pdf_files

# for file in get_all_pdf_files():
#     print(file)

