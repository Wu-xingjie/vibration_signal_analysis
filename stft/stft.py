#coding=utf-8

import os,sys
sys.path.append(os.path.curdir)
import function
import numpy
import matplotlib as plt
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
        frame_length = 100  # 设置帧长
        hop_size = 50  # 设置帧移
        frame_begin_idx = 0
        frame_end_idx = frame_begin_idx + frame_length
        frame_group = []
        undeal_data_num = len(vib_data) - frame_length
        time_list = []
        time = 0
        while(undeal_data_num > hop_size):
            frame_group.append(vib_data[frame_begin_idx : frame_end_idx])
            frame_begin_idx += hop_size
            frame_end_idx += hop_size
            time += d*hop_size
            time_list.append(time)
            undeal_data_num = len(vib_data) -  hop_size*len(frame_group) + frame_length

        if undeal_data_num > 0:
            # 1. 提取剩余的残缺数据
            last_frame = vib_data[-1*(undeal_data_num + hop_size):]
            
            # 2. 计算需要补零的长度
            pad_length = frame_length - len(last_frame)
            
            # 3. 使用 numpy.pad 或 concatenate 进行补零
            # 这里假设 vib_data 是列表，我们先转成 numpy 数组处理，再转回列表（或者保持为数组）
            import numpy as np
            last_frame_padded = np.pad(np.array(last_frame), (0, pad_length), mode='constant')
            
            # 4. 将补齐后的最后一帧加入列表
            frame_group.append(last_frame_padded)
            time_list.append(time)

        # 对每一帧进行快速傅里叶变换
        stft_group = []
        for frame in frame_group:
            freqs, mag = get_amplitude_spectrum(frame, d, "hann")
            stft_group.append([freqs, mag])
                

        freqs_axis = stft_group[0][0] 

        # 提取所有帧的幅值，并转换为 dB 尺度
        # 列表推导式：遍历 stft_group，取出每个子列表的第二个元素(mag)
        mag_linear = [item[1] for item in stft_group]

        # 将列表转换为二维 ndarray，形状为 (num_frames, freq_bins)
        mag_matrix = numpy.array(mag_linear)

        # 转换为 dB (加上 1e-12 防止 log(0) 报错)
        magnitude_db = 20 * numpy.log10(mag_matrix + 1e-12)

        # 2. 准备时间轴
        # 你的 time_list 已经记录了每一帧的时间点
        time_axis = numpy.array(time_list)

        # 3. 绘制瀑布图 (二维热力图形式)
        plt.figure(figsize=(12, 6))

        # 注意：pcolormesh 需要的 C 矩阵形状是 (len(Y), len(X))
        # 我们的 magnitude_db 目前是 (num_frames, freq_bins)，也就是 (时间, 频率)
        # 所以需要转置 (.T) 变成 (freq_bins, num_frames)
        im = plt.pcolormesh(time_axis, freqs_axis, magnitude_db.T, 
                            shading='gouraud', cmap='jet', vmin=-80, vmax=0)

        plt.title('STFT Waterfall Spectrogram')
        plt.xlabel('Time (s)')
        plt.ylabel('Frequency (Hz)')
        plt.colorbar(im, label='Amplitude (dB)')

        # 限制频率显示范围，避免高频空白太多 (根据实际信号调整)
        plt.ylim(0, 500) 

        plt.show()



        pass
    except Exception as e:
        print(e)