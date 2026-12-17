#coding=utf-8

import os,sys
sys.path.append(os.path.curdir)
import function
import numpy
import matplotlib.pyplot as plt  
from FFT.fft_ana import get_amplitude_spectrum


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
        frame_length = 20000   # 设置帧长
        hop_size = 5000  # 设置帧移
        frame_begin_idx = 0
        frame_end_idx = frame_begin_idx + frame_length
        frame_group = []
        undeal_data_num = len(vib_data) - frame_length
        time_list = [0]
        time = 0
        while(True):
            frame_group.append(vib_data[frame_begin_idx : frame_end_idx])
            frame_begin_idx += hop_size
            frame_end_idx += hop_size
            if frame_end_idx > len(vib_data):
                break
            time += d*hop_size
            time_list.append(time)
            undeal_data_num = len(vib_data) -  hop_size*len(frame_group)

        # if undeal_data_num > 0:
        #     # 1. 提取剩余的残缺数据
        #     last_frame = vib_data[-1*(undeal_data_num):]
            
        #     # 4. 将补齐后的最后一帧加入列表
        #     frame_group.append(last_frame)
        #     time_list.append(time)

        # 对每一帧进行快速傅里叶变换
        stft_group = []
        for frame in frame_group:
            freqs, mag = get_amplitude_spectrum(frame, d, "hann")
            stft_group.append([freqs, mag])
                
        # ==========================================
        # 瀑布图（时频图）绘制代码
        # ==========================================
        
        # 1. 提取频率轴（假设每帧 FFT 后的频率点数一致，取第一帧的即可）
        freqs_axis = stft_group[0][0]
        
        # 2. 提取幅值并转换为二维矩阵
        # 使用列表推导式提取所有 mag，并用 numpy.array 转换为 (num_frames, freq_bins) 的矩阵
        mag_matrix = numpy.array([item[1] for item in stft_group])
        
        # 3. 转换为 dB 尺度（振动信号动态范围大，用 dB 显示更清晰）
        # 加上 1e-12 是为了防止 log10(0) 产生 -inf 导致绘图报错
        # mag_db = 20 * numpy.log10(mag_matrix + 1e-12)
        
        # 4. 准备时间轴
        time_axis = numpy.array(time_list)

        X_time, Y_freq = numpy.meshgrid(time_axis, freqs_axis, indexing='ij')

        # 绘制曲面，设置颜色映射和去除边缘线以提升渲染速度
        # 3. 绘制三维曲面
        fig = plt.figure(figsize=(12, 8))
        ax = fig.add_subplot(111, projection='3d')
        surf = ax.plot_surface(X_time, Y_freq, mag_matrix)

        # 4. 设置坐标轴与视角
        ax.set_xlabel('Time (s)')
        ax.set_ylabel('Frequency (Hz)')
        ax.set_zlabel('Amplitude (dB)')
        ax.set_title('3D Waterfall Spectrogram (Run-up Simulation)')
        ax.view_init(elev=30, azim=-60) # 调整俯仰角和方位角，获得最佳观察视角

        plt.colorbar(surf, shrink=0.5, aspect=10, label='dB')
        plt.show()

        pass
    except Exception as e:
        print(e)