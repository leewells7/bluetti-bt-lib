from ..base_devices import BaseDeviceV2
from ..enums import ChargingMode, EcoMode
from ..fields import FieldName, UIntField, DecimalField, SwitchField, SelectField, DecimalArrayField, OffsetIntField


class EL30mini(BaseDeviceV2):
    def __init__(self):
        super().__init__(
            [
                DecimalField(FieldName.TIME_REMAINING, 104, 4, 167, min=0, max=500),
                UIntField(FieldName.DC_OUTPUT_POWER, 140, min=0, max=500),
                UIntField(FieldName.AC_OUTPUT_POWER, 142, min=0, max=500),
                UIntField(FieldName.DC_INPUT_POWER, 144, min=0, max=500),
                UIntField(FieldName.AC_INPUT_POWER, 146, min=0, max=500),
                DecimalField(FieldName.AC_INPUT_VOLTAGE, 1314, 1),
                SwitchField(FieldName.CTRL_AC, 2011),
                SwitchField(FieldName.CTRL_DC, 2012),
                SwitchField(FieldName.CTRL_ECO_DC, 2014),
                SelectField(FieldName.CTRL_ECO_TIME_MODE_DC, 2015, EcoMode),
                UIntField(FieldName.CTRL_ECO_MIN_POWER_DC, 2016),
                SwitchField(FieldName.CTRL_ECO_AC, 2017),
                SelectField(FieldName.CTRL_ECO_TIME_MODE_AC, 2018, EcoMode),
                UIntField(FieldName.CTRL_ECO_MIN_POWER_AC, 2019),
                SelectField(FieldName.CTRL_CHARGING_MODE, 2020, ChargingMode),
                SwitchField(FieldName.CTRL_POWER_LIFTING, 2021),
                DecimalField(FieldName.PACK_VOLTAGE, 100, 2, min=0, max=12),
                DecimalArrayField(FieldName.PACK_CELL_VOLTAGES, 6400, 3, 3),
                UIntField(FieldName.PACK_TEMPERATURE, 6405, min=-40, max=200),
                OffsetIntField(FieldName.INTERNAL_TEMPERATURE, 6421, offset=40, min=-40, max=250),
                UIntField(FieldName.IT_6420, 6420),
                UIntField(FieldName.IT_6421, 6421),
                UIntField(FieldName.IT_6422, 6422),
                UIntField(FieldName.IT_6423, 6423),
                UIntField(FieldName.IT_6424, 6424),
            ],
        )
