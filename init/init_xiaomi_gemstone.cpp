/*
 * SPDX-FileCopyrightText: The LineageOS Project
 * SPDX-License-Identifier: Apache-2.0
 */

#include <libinit_xiaomi_sm6375.h>

// No India/China dumps: they reuse the global fingerprint.
static const std::string sunstone_fp =
        "Redmi/sunstone_global/sunstone:14/UKQ1.240624.001/OS2.0.5.0.UMQMIXM:user/release-keys";
static const std::string moonstone_fp =
        "POCO/moonstone_p_global/moonstone:14/UKQ1.231003.002/V816.0.26.0.UMPMIXM:user/release-keys";

static const variant_info sunstone_global_info = {
        .sku = "sunstone_global",
        .brand = "Redmi",
        .device = "sunstone",
        .marketname = "Redmi Note 12 5G",
        .model = "22111317G",
        .name = "sunstone_global",
        .build_fingerprint = sunstone_fp,
};

static const variant_info sunstone_in_info = {
        .sku = "sunstone_in",
        .brand = "Redmi",
        .device = "sunstone",
        .marketname = "Redmi Note 12 5G",
        .model = "22111317I",
        .name = "sunstone_in",
        .build_fingerprint = sunstone_fp,
};

static const variant_info sunstone_cn_info = {
        .sku = "sunstone_cn",
        .brand = "Redmi",
        .device = "sunstone",
        .marketname = "Redmi Note 12 5G",
        .model = "22101317C",
        .name = "sunstone",
        .build_fingerprint = sunstone_fp,
};

static const variant_info moonstone_global_info = {
        .sku = "moonstone_p_global",
        .brand = "POCO",
        .device = "moonstone",
        .marketname = "POCO X5 5G",
        .model = "22111317PG",
        .name = "moonstone_p_global",
        .build_fingerprint = moonstone_fp,
};

static const variant_info moonstone_in_info = {
        .sku = "moonstone_p_in",
        .brand = "POCO",
        .device = "moonstone",
        .marketname = "POCO X5 5G",
        .model = "22111317PI",
        .name = "moonstone_p_in",
        .build_fingerprint = moonstone_fp,
};

static const variant_info sunstone_soc_info = {
        .soc_id = "578",
        .brand = "Redmi",
        .device = "sunstone",
        .marketname = "Redmi Note 12 5G",
        .model = "22111317G",
        .name = "sunstone_global",
        .build_fingerprint = sunstone_fp,
};

static const variant_info moonstone_soc_info = {
        .soc_id = "507",
        .brand = "POCO",
        .device = "moonstone",
        .marketname = "POCO X5 5G",
        .model = "22111317PG",
        .name = "moonstone_p_global",
        .build_fingerprint = moonstone_fp,
};

const std::vector<variant_info> variants = {
        sunstone_global_info,
        sunstone_in_info,
        sunstone_cn_info,
        moonstone_global_info,
        moonstone_in_info,
        // Unknown SKU: pick by SoC.
        sunstone_soc_info,
        moonstone_soc_info,
};
