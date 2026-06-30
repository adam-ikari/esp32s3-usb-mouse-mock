# 固件说明 (StampS3 / ESP32-S3)

本项目从 RP2040 (Raspberry Pi Pico) 移植到 **M5Stack StampS3 (ESP32-S3FN8)**。

## 需要的 CircuitPython 固件

原仓库 `fw/` 里的 UF2 是 RP2040 专用，**不能**用于 StampS3。请下载 ESP32-S3 版本：

- **CircuitPython 10.2.1 (StampS3)**
  文件名：`adafruit-circuitpython-m5stack_stamp_s3-en_US-10.2.1.uf2`
  下载页：https://circuitpython.org/board/m5stack_stamp_s3/

> 选稳定版（Stable）。开发版（alpha）可能有 bug。

## 关于 flash_nuke

原 RP2040 项目附带 `flash_nuke.uf2`，那是 RP2040 专用工具，ESP32-S3 **没有**对应的 UF2。
若需要彻底清空 flash，使用 esptool：

```bash
esptool.py --chip esp32s3 erase_flash
```

然后再刷入上面的 CircuitPython UF2 即可。
