# StampS3 刷写与使用指南

把 rpi-pico-usb-mouse 自然鼠标移动模拟器刷到 **M5Stack StampS3 (ESP32-S3)**。

## 1. 刷入 CircuitPython 固件

1. 下载 `adafruit-circuitpython-m5stack_stamp_s3-en_US-10.2.1.uf2`（见 `fw/README.md`）。
2. 按住板载 **G0 / BOOT** 按钮，插入 USB 上电，松开按钮。
3. 设备会枚举为一个 UF2 引导加载器盘（类似 `STAMPS3BOOT`）。
4. 把 UF2 文件拖进该盘 —— 设备自动重启，进入 CircuitPython，并挂载为 `CIRCUITPY` 盘。

## 2. 复制项目文件

把以下文件全部复制到 `CIRCUITPY` 盘根目录：

- `code.py`
- `boot.py`
- `pin_config.py`
- `constants.py`
- `application.py`
- `mouse_mover.py`
- `movement_modes.py`
- `pid_controller.py`
- `noise_generator.py`
- `fast_math.py`
- `fixed_point.py`
- `random_generator.py`
- `led_controller.py`
- `performance_stats.py`
- `lib/`（整个目录，含 `adafruit_hid/` 和 `neopixel.mpy`）

## 3. 运行

复制完成后按一下 **RESET**（或重新插拔 USB）。设备会：

- 作为 **USB HID 鼠标**枚举（不会出现串口 / U 盘，因 `boot.py` 已禁用）；
- 立即开始模拟自然鼠标移动；
- 板载 RGB LED 显示当前运动模式颜色（呼吸效果）。

把设备插到目标电脑上即可生效。

## 暂停 / 恢复（板载按键）

运行中**短按一次板载 G0/BOOT 按钮**即可在「移动 / 暂停」之间切换：

- 暂停时：鼠标停止移动，板载 LED 变为**白色常亮**。
- 再按一次：恢复移动，LED 回到当前模式颜色。

带 0.2s 消抖，不会误触。

> ⚠️ 注意：G0 同时是 BOOT 键。**上电/复位瞬间按住 G0 会进下载模式**，只有在设备正常运行后短按才作为暂停键。开机时不要一直按住它。

## 4. 出错指示

`code.py` 用 LED 闪烁表示错误类型：

| 颜色 | 错误类型 |
|------|----------|
| 红色闪烁 | ZeroDivisionError |
| 黄色闪烁 | MemoryError |
| 蓝色闪烁 | ImportError |
| 紫色闪烁 | 其他异常 |

## 5. 修改代码 / 调试

由于 `boot.py` 禁用了串口 (CDC) 和 U 盘，正常模式下无法直接改代码。如需调试：

1. 编辑 `boot.py`：注释掉 `usb_cdc.disable()`，取消注释 `usb_cdc.enable(console=True, data=False)`。
2. 重新刷入（按住 G0 → 上电 → 拖 UF2，或直接改文件后复位）。
3. 调试完毕后改回，恢复锁定状态。

## 与 RP2040 原版的差异

| 项目 | RP2040 原版 | StampS3 移植版 |
|------|------------|----------------|
| LED 引脚 | `board.GP16` | `board.NEOPIXEL` (GPIO21) |
| 固件 | CP 10.0.3 Pico UF2 | CP 10.2.1 StampS3 UF2 |
| flash_nuke | 自带 UF2 | 用 `esptool.py erase_flash` 替代 |
| 算法/逻辑 | — | **完全不变**，仅改 LED 引脚一行 |

> 注：ESP32-S3 的原生 USB bootloader 可被访问，因此"必须重刷才能改代码"的硬性防篡改保证比 RP2040 弱。`boot.py` 仍保留禁用 CDC/U 盘的软锁定意图。

## 硬件验证（需由用户在实机执行）

以下需要真实 StampS3 板子验证，我无法在此远程测试：

- [ ] 设备能枚举为 USB HID 鼠标并移动光标
- [ ] 125Hz 更新率（`UPDATE_INTERVAL=0.008s`）表现正常
- [ ] 板载 LED 显示模式颜色与呼吸/错误闪烁
- [ ] 各运动模式（网页浏览/页面扫描/探索/随机/圆周/聚焦）切换正常
