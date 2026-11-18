#
# SPDX-FileCopyrightText: The LineageOS Project
# SPDX-License-Identifier: Apache-2.0
#

# Audio
PRODUCT_COPY_FILES += \
    device/xiaomi/gemstone/configs/audio/audio_policy_configuration_a2dp_offload_disabled.xml:$(TARGET_COPY_OUT_VENDOR)/etc/audio_policy_configuration_a2dp_offload_disabled.xml

# Camera
PRODUCT_PACKAGES += \
    android.hardware.camera.provider@2.4-impl \
    android.hardware.camera.provider@2.4-service_64 \
    vendor.qti.hardware.camera.postproc@1.0.vendor

# Display
PRODUCT_PACKAGES += \
    vendor.qti.hardware.display.allocator@4.0-service.gemstone

PRODUCT_COPY_FILES += \
    device/xiaomi/gemstone/configs/displayconfig/display_id_4630947218746568833.xml:$(TARGET_COPY_OUT_VENDOR)/etc/displayconfig/display_id_4630947218746568833.xml \
    device/xiaomi/gemstone/configs/displayconfig/moonstone/display_id_4630947218746568833.xml:$(TARGET_COPY_OUT_VENDOR)/etc/moonstone/displayconfig/display_id_4630947218746568833.xml

# Fingerprint
PRODUCT_PACKAGES += \
    android.hardware.biometrics.fingerprint-service.xiaomi

PRODUCT_COPY_FILES += \
    device/xiaomi/gemstone/configs/idc/uinput-fpc.idc:$(TARGET_COPY_OUT_VENDOR)/usr/idc/uinput-fpc.idc \
    device/xiaomi/gemstone/configs/idc/uinput-goodixfp.idc:$(TARGET_COPY_OUT_VENDOR)/usr/idc/uinput-goodixfp.idc \
    device/xiaomi/gemstone/configs/keylayout/uinput-fpc.kl:$(TARGET_COPY_OUT_VENDOR)/usr/keylayout/uinput-fpc.kl \
    device/xiaomi/gemstone/configs/keylayout/uinput-goodix.kl:$(TARGET_COPY_OUT_VENDOR)/usr/keylayout/uinput-goodix.kl

# Health
PRODUCT_PACKAGES += \
    vendor.lineage.health-service.default

# ICHG 0 stops charging while the input keeps powering the system.
$(call soong_config_set,lineage_health,charging_control_charging_path,/sys/class/power_supply/battery/constant_charge_current)
$(call soong_config_set,lineage_health,charging_control_charging_enabled,6000000)
$(call soong_config_set,lineage_health,charging_control_charging_disabled,0)

# Init
PRODUCT_PACKAGES += \
    init.gemstone.rc

$(call soong_config_set,libinit,vendor_init_lib,//$(LOCAL_PATH):init_xiaomi_gemstone)

# Input
PRODUCT_COPY_FILES += \
    device/xiaomi/gemstone/configs/keylayout/fts_ts.kl:$(TARGET_COPY_OUT_VENDOR)/usr/keylayout/fts_ts.kl \
    device/xiaomi/gemstone/configs/keylayout/holi-qrdsku1-snd-card_Button_Jack.kl:$(TARGET_COPY_OUT_VENDOR)/usr/keylayout/holi-qrdsku1-snd-card_Button_Jack.kl

# NFC
PRODUCT_PACKAGES += \
    android.hardware.nfc-service.st

# Overlay
PRODUCT_PACKAGES += \
    ApertureOverlayGemstone \
    FrameworkOverlayGemstone \
    FrameworkOverlayMoonstone \
    SettingsOverlayGemstone \
    SystemUIOverlayGemstone \
    WifiOverlayGemstone

# Permissions
PRODUCT_COPY_FILES += \
    frameworks/native/data/etc/android.hardware.nfc.hce.xml:$(TARGET_COPY_OUT_VENDOR)/etc/permissions/android.hardware.nfc.hce.xml \
    frameworks/native/data/etc/android.hardware.nfc.hcef.xml:$(TARGET_COPY_OUT_VENDOR)/etc/permissions/android.hardware.nfc.hcef.xml \
    frameworks/native/data/etc/android.hardware.nfc.uicc.xml:$(TARGET_COPY_OUT_VENDOR)/etc/permissions/android.hardware.nfc.uicc.xml \
    frameworks/native/data/etc/android.hardware.nfc.xml:$(TARGET_COPY_OUT_VENDOR)/etc/permissions/android.hardware.nfc.xml

# Power
$(call soong_config_set,qtipower,tap_to_wake_node,/sys/bus/i2c/drivers/fts_ts/2-0038/fts_gesture_mode)

# Sensors
PRODUCT_COPY_FILES += \
    device/xiaomi/gemstone/configs/sensors/hals.conf:$(TARGET_COPY_OUT_VENDOR)/etc/sensors/hals.conf

# Shipping API
PRODUCT_SHIPPING_API_LEVEL := 31
BOARD_SHIPPING_API_LEVEL := 30

# Soong namespaces
PRODUCT_SOONG_NAMESPACES += \
    $(LOCAL_PATH)

# Inherit from the common OEM chipset makefile.
$(call inherit-product, device/xiaomi/sm6375-common/common.mk)

# Inherit from the proprietary files makefile.
$(call inherit-product, vendor/xiaomi/gemstone/gemstone-vendor.mk)
