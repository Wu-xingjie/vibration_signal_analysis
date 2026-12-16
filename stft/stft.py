#coding=utf-8

import numpy
import sys
import matplotlib as plt


if __name__ == "__main__":
    try:
        print(sys.argv)
        if len(sys.argv) != 5:
            raise RuntimeError("[ERROR] 输入参数错误")
        # 读取振动数据
        excel_path = sys.argv[1]
        col_num = sys.argv[2]
        start_read_line = int(sys.argv[3])
        d = float(sys.argv[4])
        vib_data = function.read_vib_data(excel_path, col = col_num, start_read_line = start_read_line)

        # 短时傅里叶变换
        # 取帧
        frame_length = 100  # 设置帧长
        hop_size = 50  # 设置帧移
        frame_begin_idx = 0
        frame_end_idx = frame_begin_idx + frame_length
        frame_group = []
        undeal_data_num = len(vib_data) - frame_length
        while(undeal_data_num > hop_size):
            frame_group.append(vib_data[frame_begin_idx : frame_end_idx])
            frame_begin_idx += hop_size
            frame_end_idx += hop_size
            undeal_data_num = len(vib_data) -  hop_size*len(frame_group) + frame_length
        if undeal_data_num != 0:
            frame_group.append(vib_data[-1*(undeal_data_num + hop_size):])

        # 对每一帧进行快速傅里叶变换
        stft_group = []
        for frame in frame_group:
            
        # plt.plot(freq, magnitude)
        plt.xlabel('Frequency (Hz)')
        plt.ylabel('Amplitude')
        plt.grid(True)
        plt.show()


        pass
    except Exception as e:
        print(e)