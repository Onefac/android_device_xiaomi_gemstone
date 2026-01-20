#
# SPDX-FileCopyrightText: The LineageOS Project
# SPDX-License-Identifier: Apache-2.0
#

DEVICE_PATH := device/xiaomi/gemstone

# Include the common OEM chipset BoardConfig.
include device/xiaomi/sm6375-common/BoardConfigCommon.mk

# Include the proprietary files BoardConfig.
include vendor/xiaomi/gemstone/BoardConfigVendor.mk
