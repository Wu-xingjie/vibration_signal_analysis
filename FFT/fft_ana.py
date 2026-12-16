import numpy as np
import matplotlib.pyplot as plt
import openpyxl
import function
import os,sys

def get_amplitude_spectrum(vib_data, d, window='hann'):
    """
    计算实数振动信号的物理幅值谱
    :param d: 采样间隔（秒），非采样率
    :return: freqs(Hz), magnitude(与输入同单位)
    """
    x = vib_data - np.mean(vib_data)      # 去直流
    N = len(x)

    w = np.hanning(N) if window == 'hann' else np.ones(N) 
    X = np.fft.rfft(x * w)
    freqs = np.fft.rfftfreq(N, d=d)

    # 关键：分母用 window.sum()，而非 N
    mag = 2.0 * np.abs(X) / w.sum()
    mag[0] /= 2.0                          # 直流不乘2
    if N % 2 == 0:
        mag[-1] /= 2.0                     # Nyquist 无镜像

    return freqs, mag

def get_rms(data):
    if len(data) == 0:
        raise ValueError("[ERROR] 数组为空")
    return np.power((np.mean((data - np.mean(data))**2)), 0.5)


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
        
        # 时域分析
        vib_max_mag = np.max(vib_data)
        vib_rms = get_rms(vib_data)


        # 对振动数据进行快速傅里叶变换
        freq, magnitude = get_amplitude_spectrum(vib_data, d=d, window="hann")
        fft_max_mag = np.max(magnitude)
        fft_rms = get_rms(magnitude)


        plt.plot(freq, magnitude)
        plt.xlabel('Frequency (Hz)')
        plt.ylabel('Amplitude')
        plt.grid(True)
        plt.show()


        pass
    except Exception as e:
        print(e)
