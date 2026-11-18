#!/usr/bin/env -S PYTHONPATH=../../../tools/extract-utils python3
#
# SPDX-FileCopyrightText: The LineageOS Project
# SPDX-License-Identifier: Apache-2.0
#

import re

from os import path
from runpy import run_path

from extract_utils.main import (
    ExtractUtils,
    ExtractUtilsModule,
)
from extract_utils.fixups_lib import (
    lib_fixups,
    lib_fixups_user_type,
)
from extract_utils.file import File
from extract_utils.fixups_blob import (
    BlobFixupCtx,
    blob_fixup,
    blob_fixups_user_type,
)

namespace_imports = [
    'device/xiaomi/sm6375-common',
    'vendor/xiaomi/sm6375-common',
    'hardware/qcom-caf/wlan',
    'hardware/qcom-caf/blair',
    'hardware/xiaomi',
    'vendor/qcom/opensource/commonsys-intf/display',
]

lib_fixups: lib_fixups_user_type = {
    **lib_fixups,
}

def blob_fixup_cap_camcorder_profiles(
    ctx: BlobFixupCtx,
    file: File,
    file_path: str,
    caps: dict[int, tuple[int, int]],
    *args,
    **kwargs,
):
    # Drop profiles above what each camera streams, clamp the 1080p/high ones
    def cap_block(block: str, w: int, h: int) -> str:
        def cap_profile(m: re.Match) -> str:
            p = m.group(0)
            if int(re.search(r'width="(\d+)"', p).group(1)) <= w:
                return p
            if re.match(r'\s*<EncoderProfile quality="\w*(high|1080p)"', p):
                p = re.sub(r'width="\d+"', f'width="{w}"', p)
                return re.sub(r'height="\d+"', f'height="{h}"', p)
            return ''

        return re.sub(
            r'\s*<EncoderProfile .*?</EncoderProfile>', cap_profile, block, flags=re.S
        )

    with open(file_path, 'r', encoding='utf-8') as f:
        data = f.read()
    for cam, (w, h) in caps.items():
        data = re.sub(
            rf'<CamcorderProfiles cameraId="{cam}">.*?</CamcorderProfiles>',
            lambda m: cap_block(m.group(0), w, h),
            data,
            flags=re.S,
        )
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(data)


panel_convert = run_path(path.join(path.dirname(path.abspath(__file__)), '../sm6375-common/panel-convert.py'))


def blob_fixup_qdcm_calib(ctx: BlobFixupCtx, file: File, file_path: str, *args, **kwargs):
    panel_convert['convert_file'](file_path, file_path)


blob_fixups: blob_fixups_user_type = {
    (
        'vendor/lib64/libalLDC.so',
        'vendor/lib64/libalhLDC.so',
    ): blob_fixup()
        .clear_symbol_version('AHardwareBuffer_allocate')
        .clear_symbol_version('AHardwareBuffer_describe')
        .clear_symbol_version('AHardwareBuffer_lock')
        .clear_symbol_version('AHardwareBuffer_release')
        .clear_symbol_version('AHardwareBuffer_unlock'),
    # Don't downmix VoIP RX to mono on a stereo PCM (pure AOSP path, stock runs vendor enhanced)
    'vendor/lib64/hw/audio.primary.holi.so': blob_fixup()
        .sig_replace('e8 12 49 b9 f9 0f 40 f9 68 e1 ff 34', 'e81249b9f90f40f91f2003d5'),
    # Take the vendor enhanced framework path to expose the auxiliary cameras
    'vendor/lib64/hw/com.qti.chi.override.so': blob_fixup()
        .sig_replace('ed 1f 04 94 20 0a 00 34', '20008052200a0034'),
    'vendor/lib64/camera/components/com.qti.node.mialgocontrol.so': blob_fixup()
        .add_needed('libpiex_shim.so'),
    # The Snapdragon color manager only reads JSON V3 panel calibrations
    (
        'vendor/etc/display/qdcm_calib_data_xiaomi_m17_38_0c_0a_fhd_dsc_video_dsi_panel.json',
        'vendor/etc/moonstone/display/qdcm_calib_data_xiaomi_m17_38_0c_0a_fhd_dsc_video_dsi_panel.json',
    ): blob_fixup()
        .call(blob_fixup_qdcm_calib, need_tmp_dir=False),
    # The A14 google/vendor codec lists are not shipped, Dolby is (like media_codecs_blair.xml)
    'vendor/etc/media_codecs_blair_lite.xml': blob_fixup()
        .regex_replace(r' *<Include href="media_codecs_(google|vendor)_\w+\.xml" />\n', '')
        .regex_replace('<MediaCodecs>\n', '<MediaCodecs>\n    <Include href="media_codecs_dolby_audio.xml" />\n'),
    # Video encoding tops out at 1080p, macro streams up to 1440x1080
    'vendor/etc/media_profiles_vendor.xml': blob_fixup()
        .call(blob_fixup_cap_camcorder_profiles, {0: (1920, 1080), 1: (1920, 1080), 2: (1920, 1080), 3: (1440, 1080), 4: (1920, 1080)}, need_tmp_dir=False),
    # Use 128x32 instead of the blair-only 512x512 NV21_ZSL layout (the GPU node assumes the implicit one)
    'vendor/lib64/libcamxexternalformatutils.so': blob_fixup()
        .sig_replace('df ed 07 71 c0 df ff 54', 'dffd3f71c0dfff54')
        .sig_replace('df 09 09 71 80 df ff 54', 'dffd3f7180dfff54')
        .sig_replace('bf ed 07 71 00 f2 ff 54', 'bffd3f7100f2ff54')
        .sig_replace('bf 09 09 71 c0 f1 ff 54', 'bffd3f71c0f1ff54')
        .sig_replace('7f ed 07 71 a0 eb ff 54', '7ffd3f71a0ebff54')
        .sig_replace('7f 09 09 71 60 eb ff 54', '7ffd3f7160ebff54')
        .sig_replace('5f ed 07 71 80 fa ff 54', '5ffd3f7180faff54')
        .sig_replace('5f 09 09 71 40 fa ff 54', '5ffd3f7140faff54')
        .sig_replace('5f ed 07 71 c0 fa ff 54', '5ffd3f71c0faff54')
        .sig_replace('5f 09 09 71 80 fa ff 54', '5ffd3f7180faff54')
        .sig_replace('3f ed 07 71 e0 fc ff 54', '3ffd3f71e0fcff54')
        .sig_replace('3f 09 09 71 a0 fc ff 54', '3ffd3f71a0fcff54')
        .sig_replace('13 01 00 00 40 00 00 00 40 00 00 00 00 10 00 00', '13010000800000002000000000100000'),
    # Use gralloc (MMM) NV12 alignment for internal node buffers instead of legacy msm_media_info 512
    'vendor/lib64/libcom.qti.chinodeutils.so': blob_fixup()
        .sig_replace('00 11 00 11 17 0f 0f 0f 0f 09 09 00 00 11 00 11 17 0f 0f 0f 0f 09 09 00', '11110011170f0f0f0f09090011110011170f0f0f0f090900')
        .sig_replace('00 02 00 00 20 00 00 00 00 02 00 00 20 00 00 00', '20000000200000000002000020000000')
        .sig_replace('00 01 00 00 10 00 00 00 00 01 00 00 20 00 00 00', '10000000100000000001000020000000')
        .sig_replace('8b fd 03 11 68 5d 18 12', '8b3d0011686d1c12')
        .sig_replace('30 03 08 31', '30830031')
        .sig_replace('69 5b 17 12', '696b1b12'),
    # Silence CamX info logs (~1700 lines per minute)
    'vendor/etc/camera/camxoverridesettings.txt': blob_fixup()
        .regex_replace('logInfoMask=.*', 'logInfoMask=0x0'),
    'vendor/lib64/hw/fingerprint.fpc.default.so': blob_fixup()
        .fix_soname()
        .replace_needed('libion.so', 'libion_dmabufheap.so'),
    'vendor/lib64/hw/fingerprint.goodix.default.so': blob_fixup()
        .fix_soname(),
    (
        'vendor/lib64/libacdbloader.so',
        'vendor/lib64/libgf_ca.so',
    ): blob_fixup()
        .replace_needed('libion.so', 'libion_dmabufheap.so'),
    'vendor/lib64/libvendor.goodix.hardware.biometrics.fingerprint@2.1.so': blob_fixup()
        .add_needed('libhidlbase_shim.so'),
    # Spring libkeymasterdeviceutils names the same getter getKeymasterAPIVersion
    'vendor/lib64/libqtikeymaster4.so': blob_fixup()
        .binary_regex_replace(b'27getKeymasterAPIMinorVersionEv', b'22getKeymasterAPIVersionEv\x00\x00\x00\x00\x00'),
    'vendor/lib64/libwvhidl.so': blob_fixup()
        .add_needed('libcrypto_shim.so'),
    'vendor/etc/wifi/WCNSS_qcom_cfg.ini': blob_fixup()
        .add_line_if_missing('# Allow SAP on the STA DFS channel (SCC), no MCC on this chip')
        .add_line_if_missing('g_sta_sap_scc_on_dfs_chan=1'),
}

module = ExtractUtilsModule(
    'gemstone',
    'xiaomi',
    blob_fixups=blob_fixups,
    lib_fixups=lib_fixups,
    namespace_imports=namespace_imports,
    check_elf=True,
)

if __name__ == '__main__':
    utils = ExtractUtils.device(module)
    utils.run()
