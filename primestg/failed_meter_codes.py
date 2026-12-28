# -*- coding: utf-8 -*-

ERROR_CATEGORIES = {
    '0': 'Unespecified error',
    '1': 'DC errors',
    '2': 'PRIME errors',
    '3': 'Meter errors (COSEM)',
    '4': '',
    '5': 'RTU-LS errors'
}

ERROR_CODES = {
    '0': {
        '0': 'Unspecified error',
    },
    '1': {
        '0': 'Unspecified DC/RTU error',
        '1': 'Inactive meter/LS (meter does not exist in DC/RTU database)',
        '2': 'DC/RTU internal error (software)',
        '3': 'DC/RTU internal error (hardware)',
        '4': 'Timeout is reached without accessing mete or no data found in RTU',
    },
    '2': {
        '0': 'General/Unspecified PRIME error',
        '1': 'Meter in temporary failure (TF)',
        '2': 'Meter in temporary failure (PF)',
        '3': 'Meter in key pending failure (AKP)',
        '4': 'Meter in active key wrong failure: Bad LLS (AKW2)',
        '5': 'Meter in active key wrong failure: Bad HLS (AKW3)',
        '6': 'Meter in active key wrong failure: Bad GUEK and/or GAK(AKW4)',
        '7': 'Invalid meter/SN PRIME connectivity data',
        '8': 'Invalid BN PRIME connectivity reference data',
    },
    '3': {
        '0': 'General/Unspecified COSEM error',
        '1': 'Authentication failure',
        '2': 'Data error (malformed, partially received…)',
        '3': 'No data found in meter',
        '4': 'Order execution rejected from the meter (write)',
        '5': 'Order execution accepted (write) but not confirmed (read)',
        '6': 'Order execution rejected from DC (e.g., because previous reports are not executed correctly, state initial incorrect for order execution…)',
        '7': 'Meter “Master Key” Update Fails',
        '8': 'Meter “Global Unicast encryption Key” Update Fails',
        '9': 'Meter “Global authentication key” Update Fails',
        '10': 'Meter “LLS secret” Update Fails',
        '11': 'Meter “HLS secret” Update Fails',
        '12': 'Meter Security activate method fails',
        '13': 'Meter is not secure',
        '14': 'Meter “Local Security Client LLS Secret” Update Fails',
        '15': 'Meter “Reading Client LLS Secret” Update Fails',
        '16': 'Meter “Iberdrola FW Update Public Key” Update Fails (Bad Key Wrap)',
        '17': 'Meter “Iberdrola FW Update Public Key” Update Fails (Bad GCM Tag)',
        '18': 'Meter “Manufacturer FW Update Public Key” Update Fails (Bad Key Wrap)',
        '19': 'Meter “Manufacturer FW Update Public Key” Update Fails (Bad GCM Tag)',
        '20': 'Meter “Iberdrola FW Update Public Key” Update Fails (Unique ID check failure)',
        '21': 'Meter “Manufacturer FW Update Public Key” Update Fails (Unique ID check failure)',
        '22': 'Meter Image verification failed (Bad Iberdrola Signature)',
        '23': 'Meter Image verification failed (Bad Manufacturer Signature)',
        '24': 'Meter Image verification failed (Bad CRC)',
        '25': 'Failure in GUEK Invocation Counter in message from Meter',
        '26': 'Failure in DED Invocation Counter in message from Meter',
    },
    '4': {

    },
    '5': {
        '0': 'Unspecified Communication error',
        '1': 'LS card in temporary failure (TF)',
        '2': 'LS card in permanent failure (PF)',
        '3': 'Data error (malformed, partially received…)',
        '4': 'No data found in LS card',
        '5': 'Order execution rejected from the LS card (write)',
        '6': 'Order execution accepted (write) but not confirmed (read)',
        '7': 'Order execution rejected from RTU (e.g. because previous reports are not executed correctly, state initial incorrect for order execution…)',
        '8': 'Fw update timeout',
    }
}

def get_meter_failed_cat_text(errcat):
    cat_id = '{}'.format(errcat)
    cat_text = ERROR_CATEGORIES.get(cat_id, 'Unespecified Category ({})'.format(errcat))

    return cat_text

def get_meter_failed_error_text(errcat, errcode):
    err_id = '{}'.format(errcode)
    cat_id = '{}'.format(errcat)
    err_codes = ERROR_CODES.get(cat_id, {'-1': ''})
    err_text = err_codes.get(err_id, 'Unespecified Error Code ({})'.format(errcode))

    return err_text

def get_meter_failed_text(errcat, errcode):

    cat_text = get_meter_failed_cat_text(errcat)
    error_text = get_meter_failed_error_text(errcat, errcode)

    return cat_text + ': ' + error_text