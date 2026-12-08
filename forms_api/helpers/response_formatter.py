"""Response formatter helpers for the KPA Forms API."""

BOGIE_FORM_NUMBER = "WHEEL-2025-002"
WHEEL_FORM_NUMBER = "WHEEL-2025-002"


def _success_response(data, message):
    """Build the common success response envelope."""
    return {
        "data": data,
        "message": message,
        "success": True,
    }


def format_bogie_checksheet_response(bogie_checksheet):
    """Format a submitted bogie checksheet response."""
    data = {
        "formNumber": BOGIE_FORM_NUMBER,
        "inspectionBy": bogie_checksheet.inspection_by,
        "inspectionDate": bogie_checksheet.inspection_date,
        "status": "Saved",
    }
    return _success_response(
        data,
        "Bogie checksheet submitted successfully.",
    )


def format_wheel_specification_post_response(wheel_spec):
    """Format a submitted wheel specification response."""
    data = {
        "formNumber": WHEEL_FORM_NUMBER,
        "status": "Saved",
        "submittedBy": "user_id_122",
        "submittedDate": "2025-08-04",
    }
    return _success_response(
        data,
        "Wheel specification submitted successfully.",
    )


def format_wheel_specification_get_response(wheel_specs):
    """Format wheel specifications for the collection response."""
    formatted_specs = [
        {
            "fields": {
                "axleBoxHousingBoreDia": spec.axle_box_housing_bore_dia,
                "bearingSeatDiameter": spec.bearing_seat_diameter,
                "condemningDia": spec.condemning_dia,
                "intermediateWWP": spec.intermediate_wwp,
                "lastShopIssueSize": spec.last_shop_issue_size,
                "rollerBearingBoreDia": spec.roller_bearing_bore_dia,
                "rollerBearingOuterDia": spec.roller_bearing_outer_dia,
                "rollerBearingWidth": spec.roller_bearing_width,
                "treadDiameterNew": spec.tread_diameter_new,
                "variationSameAxle": spec.variation_same_axle,
                "variationSameBogie": spec.variation_same_bogie,
                "variationSameCoach": spec.variation_same_coach,
                "wheelDiscWidth": spec.wheel_disc_width,
                "wheelGauge": spec.wheel_gauge,
                "wheelProfile": spec.wheel_profile,
            },
            "formNumber": spec.form_number,
            "submittedBy": spec.submitted_by,
            "submittedDate": spec.submitted_date,
        }
        for spec in wheel_specs
    ]

    return _success_response(
        formatted_specs,
        "Filtered wheel specification forms fetched successfully.",
    )
