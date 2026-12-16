import numpy as np
import matplotlib.pyplot as plt
import openpyxl

import os,sys

def is_digit(data:str):
    result = False
    try:
        a = float(data)
        result = True
    except:
        result = False
    return result

def read_vib_data(excel_path:str, col:str, start_read_line = None):
    if not os.path.exists(excel_path):
        raise FileNotFoundError("[ERROR] 文件不存在：{}".format(excel_path))
    
    # 读取振动数据
    workbook = openpyxl.load_workbook(excel_path)
    result = []
    for sheet in workbook.worksheets:
        col_val = sheet[col]

        for i in range(len(col_val)):
            if start_read_line != None and i + 1 < start_read_line:
                continue
            data = col_val[i]
            if is_digit(data.value):
                result.append(data.value)   

    workbook.close()

    return result