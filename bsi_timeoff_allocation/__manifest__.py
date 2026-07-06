# -*- coding: utf-8 -*-
{
    "name": "Multiple Timeoff Allocation",
    "author": "Botspot Infoware Pvt. Ltd.",
    "category": "Time Off",
    "summary": """ Allocate time off for multiple employees in one go. Simplifies bulk leave allocation with monthly distribution. """,
    "website": "https://www.botspotinfoware.com",
    "company": "Botspot Infoware Pvt. Ltd.",
    "maintainer": "Botspot Infoware Pvt. Ltd.",
    "description": """ This module allows HR managers to efficiently create time-off allocations for multiple employees at once.
                        It supports automatic monthly allocation within a selected date range, reducing manual effort and 
                        ensuring accurate leave distribution across employees.""",
    "version": "18.1",
    "depends": ["hr_holidays"],
    "data": [
        "security/ir.model.access.csv",
        'wizard/timeoff_allocation.xml',
    ],
    "images": ["static/description/Banner.gif"],
    "license": "OPL-1",
    "price": 9.00,
    "currency": "USD",
    "installable": True,
    "application": True,
    "auto_install": False,
}
