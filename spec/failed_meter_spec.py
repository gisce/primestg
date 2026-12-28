 # -*- coding: utf-8 -*-
from expects import expect, raise_error, be_a, equal, match

from primestg.failed_meter_codes import ERROR_CATEGORIES, ERROR_CODES
from primestg.failed_meter_codes import get_meter_failed_text, get_meter_failed_cat_text, get_meter_failed_error_text
from datetime import date, datetime
import six


with description('Failed Meters'):
    with context("Categories"):
        with context('get_meter_failed_error_text'):
            with it('gets error description with text'):
                for errcat, txt in ERROR_CATEGORIES.items():
                    text = get_meter_failed_cat_text(errcat)
                    expect(text).to(equal(txt))
            with it('gets error description with integer'):
                for errcat, txt in ERROR_CATEGORIES.items():
                    errcat_int = int(errcat)
                    text = get_meter_failed_cat_text(errcat_int)
                    expect(text).to(equal(txt))
            with it('returns unespecified when not available'):
                expected_text = 'Unespecified Category (9)'
                errcat = '9'
                text = get_meter_failed_cat_text(errcat)
                expect(text).to(equal(expected_text))
                errcat = 9
                text = get_meter_failed_cat_text(errcat)
                expect(text).to(equal(expected_text))

    with context("Error codes"):
        with context('get_meter_failed_error_text'):
            with it('gets error code description from text'):
                for cat in ERROR_CATEGORIES:
                    for errcode, txt in ERROR_CODES[cat].items():
                        text = get_meter_failed_error_text(cat, errcode)
                        expect(text).to(equal(txt))
            with it('gets error code description from integer'):
                for cat in ERROR_CATEGORIES:
                    for errcode, txt in ERROR_CODES[cat].items():
                        errcode_int = int(errcode)
                        text = get_meter_failed_error_text(cat, errcode_int)
                        expect(text).to(equal(txt))
            with it('returns unespecified when not available'):
                expected_text = 'Unespecified Error Code (9)'
                errcode = '9'
                text = get_meter_failed_error_text(9, errcode)
                expect(text).to(equal(expected_text))
                errcode = 9
                text = get_meter_failed_error_text(9, errcode)
                expect(text).to(equal(expected_text))

    with context("Full string"):
        with context('get_meter_failed_text'):
            with it('gets category: code description'):
                for errcat in ERROR_CATEGORIES:
                    cat_text = ERROR_CATEGORIES[errcat]
                    for errcode in ERROR_CODES[errcat]:
                        text = ERROR_CODES[errcat][errcode]
                        expected_text = cat_text + ': ' + text
                        func_text = get_meter_failed_text(errcat, errcode)
                        expect(expected_text).to(equal(func_text))

            with it('returns unespecified when not available'):
                expected_text = 'Unespecified Category (8): Unespecified Error Code (9)'
                text = get_meter_failed_text('8', '9')
                expect(text).to(equal(expected_text))
                text = get_meter_failed_text(8, 9)
                expect(text).to(equal(expected_text))
                text = get_meter_failed_text('8', 9)
                expect(text).to(equal(expected_text))
                text = get_meter_failed_text(8, '9')
                expect(text).to(equal(expected_text))