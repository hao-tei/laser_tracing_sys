import caio
import ctypes
import ctypes.wintypes
import sys

class LaserOutput:
    def __init__(self):
        # --- 属性初始化 ---
        self.err_str = ctypes.create_string_buffer(256)
        self.lret = ctypes.c_long()
        self.aio_id = ctypes.c_short()
        self.device_name = b"AIO001"
        self.AoRange = int(0)
        self.AoChannels = int(2)
        self.MaxAoChannels = ctypes.c_short()
        self.AoData = ctypes.c_float()

        # --- 初期化処理 ---
        self.lret.value = caio.AioInit(self.device_name, ctypes.byref(self.aio_id))
        if self.lret.value != 0:
            caio.AioGetErrorString(self.lret, self.err_str)
            print(f"AioInit = {self.lret.value} : {self.err_str.value.decode('sjis')}")
            sys.exit()

        # デバイスリセット
        self.lret.value = caio.AioResetDevice(self.aio_id)
        if self.lret.value != 0:
            caio.AioGetErrorString(self.lret, self.err_str)
            print(f"AioResetDevice = {self.lret.value} : {self.err_str.value.decode('sjis')}")
            caio.AioExit(self.aio_id)
            sys.exit()

        # 出力レンジ設定
        self.lret.value = caio.AioSetAoRangeAll(self.aio_id, self.AoRange)
        if self.lret.value != 0:
            caio.AioGetErrorString(self.lret, self.err_str)
            print(f"AioSetAoRangeAll = {self.lret.value} : {self.err_str.value.decode('sjis')}")
            caio.AioExit(self.aio_id)
            sys.exit()

        # 最大チャネル数取得
        self.lret.value = caio.AioGetAoMaxChannels(self.aio_id, ctypes.byref(self.MaxAoChannels))
        if self.lret.value != 0:
            caio.AioGetErrorString(self.lret, self.err_str)
            print(f"AioGetAoMaxChannels = {self.lret.value} : {self.err_str.value.decode('sjis')}")
            caio.AioExit(self.aio_id)
            sys.exit()

        # チャネル数範囲チェック
        if (self.AoChannels < 1) or (self.AoChannels > self.MaxAoChannels.value):
            print("\nチャネル数が設定可能範囲外です\n")
            caio.AioExit(self.aio_id)
            sys.exit()

    # 数値判定
    def isnum(self, s, base):
        try:
            if base == 10:
                int(s, 10)
            else:
                float(s)
        except:
            return False
        return True

    # 出力処理
    def output_laser(self, v):
        # アナログ出力データの設定
        if (self.AoRange == caio.P20MA) or (self.AoRange == caio.P4TO20MA) or (self.AoRange == caio.PM20MA):
            #print("\nアナログ出力データを電流で入力してください")
            for i in range(self.AoChannels):
                while True:
                    print(f"チャネル{i} : ", end='')
                    buf = input()
                    if not self.isnum(buf, 0):
                        continue
                    self.AoData[i] = float(buf)
                    break
        else:
            #print("\nアナログ出力データを電圧で入力してください")
            for i in range(self.AoChannels):
                while True:
                    buf = v[i]
                    if not self.isnum(buf, 0):
                        continue
                    self.AoData[i] = float(buf)
                    break
        # 指定チャネルを1回アナログ出力
        self.lret.value = caio.AioMultiAoEx(self.aio_id, self.AoChannels, self.AoData)
        # デバイスの終了
        if self.lret.value != 0:
            caio.AioGetErrorString(self.lret, self.err_str)
            print(f"AioMultiAoEx = {self.lret.value} : {self.err_str.value.decode('sjis')}")
            caio.AioExit(self.aio_id)
            sys.exit()

