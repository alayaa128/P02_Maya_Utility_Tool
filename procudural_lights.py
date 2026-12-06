import importlib

from PySide6 import QtWidgets, QtCore
from shiboken6 import wrapInstance

import maya.OpenMayaUI as omui
import maya.cmds as cmds

# need a class for outdoor lights maybe
# within my outdoor lights, will have day, night, and sunset
# 2 point lights, and one directional light

#class for indoor lights
# within indoor, will have day, night, club lights
# 2 point lights, one rim light

# need a mood section for both, happy, sad, dramatic
# certain lights will be created only if those checkboxes or 
# drop down menus are checked


class Lights():

    def create(self, key_color, fill_color, back_color):
        light_grp = []
        keylight = self.create_keylight(key_color)
        fillight = self.create_fillight(fill_color)
        backlight = self.create_backlight(back_color)
        light_grp.append(keylight)
        light_grp.append(fillight)
        light_grp.append(backlight)
        scene_lights_grp = cmds.group(light_grp, name="Scene lights")

        return scene_lights_grp

    def create_keylight(self, color):
        keylight = cmds.spotLight(name="keylight", intensity=10000.0, rgb=color, decayRate=2, penumbra=4.6, coneAngle=87.6, useRayTraceShadows=True, position=[124, 44, 31], rotation=[-21, 69, 0])

        return keylight

    def create_fillight(self, color):
        fillight = cmds.spotLight(name="fillight", intensity=7000.0, rgb=color, decayRate=2, penumbra=4.6, coneAngle=87.6, useRayTraceShadows=True, position=[-184, 39, 31], rotation=[-18, -58, 0])

        return fillight

    def create_backlight(self, color):
        backlight = cmds.directionalLight(name="backlight", intensity=3.0, rgb=color, rotation=[-17.4, 0, 0])

        return backlight


def get_main_maya_win():
    main_win = omui.MQtUtil.mainWindow()
    return wrapInstance(int(main_win), QtWidgets.QWidget)


class LightsGUI(QtWidgets.QDialog):

    def __init__(self):
        super().__init__(parent=get_main_maya_win())
        self.light_generator = Lights()

        self.light_colors = {

            "outdoor_day": {
                "key": [1.0, 0.95, 0.714],
                "fill": [0.382, 0.8, 1.0],
                "back": [1.0, 1.0, 0.865]
            },

            "outdoor_night": {
                    "key": [0.025, 0.047, 1.0],
                    "fill": [0.406, 0.224, 0.760],
                    "back": [0.122, 0.101, 0.272]
            },

            "outdoor_sunset": {
                    "key": [1.0, 0.0, 0.887],
                    "fill": [0.76, 0.639, 0.03],
                    "back": [0.8, 0.4, 0.131]
            },

            "indoor_day": {
                    "key": [0.561, 0.9, 1.0],
                    "fill": [1.0, 1.0, 0.845],
                    "back": [0.504, 0.504, 0.504]
            },

            "indoor_night": {
                    "key": [1.0, 0.6, 0.3],
                    "fill": [0.2, 0.3, 0.7],
                    "back": [0.178, 0.243, 0.504]
            },

            "indoor_club": {
                    "key": [0.0, 1.0, 0.14],
                    "fill": [0.0, 0.441, 1.0],
                    "back": [0.471, 0.153, 0.373]
            }
        }

        self.setWindowTitle("Procedural Lights")
        self.setMinimumSize(300, 200)
        self.setWindowFlags(self.windowFlags() |
                            QtCore.Qt.WindowType.WindowStaysOnTopHint)
        self.create_layout()
        self.create_connections()

    def create_layout(self):
        self.main_lay = QtWidgets.QVBoxLayout()
        self._form_ui()
        self.create_btn = QtWidgets.QPushButton("Light it Up!")
        self.main_lay.addWidget(self.create_btn)
        self.setLayout(self.main_lay)

    def _form_ui(self):
        self.form_lay = QtWidgets.QHBoxLayout()
        self.outdoor_lay = QtWidgets.QVBoxLayout()

        self.outdoor_chk = QtWidgets.QCheckBox("Outside Scene")
        self.o_day_radbtn = QtWidgets.QRadioButton("Day(noon)")
        self.o_night_radbtn = QtWidgets.QRadioButton("Night")
        self.o_sunset_radbtn = QtWidgets.QRadioButton("Sunset")

        self.outdoor_lay.addWidget(self.outdoor_chk)
        self.outdoor_lay.addWidget(self.o_day_radbtn)
        self.outdoor_lay.addWidget(self.o_night_radbtn)
        self.outdoor_lay.addWidget(self.o_sunset_radbtn)

        self.indoor_lay = QtWidgets.QVBoxLayout()

        self.indoor_chk = QtWidgets.QCheckBox("Inside Scene")
        self.i_day_radbtn = QtWidgets.QRadioButton("Day(noon)")
        self.i_night_radbtn = QtWidgets.QRadioButton("Night")
        self.i_club_radbtn = QtWidgets.QRadioButton("Club lights")
        
        self.indoor_lay.addWidget(self.indoor_chk)
        self.indoor_lay.addWidget(self.i_day_radbtn)
        self.indoor_lay.addWidget(self.i_night_radbtn)
        self.indoor_lay.addWidget(self.i_club_radbtn)

        self.form_lay.addLayout(self.outdoor_lay)
        self.form_lay.addLayout(self.indoor_lay)
               
        self.main_lay.addLayout(self.form_lay)

    def create_connections(self):
        self.create_btn.clicked.connect(self.create)

    def selected_color(self):

        if self.outdoor_chk.isChecked():

            if self.o_day_radbtn.isChecked():
                return "outdoor_day"

            elif self.o_night_radbtn.isChecked():
                return "outdoor_night"

            elif self.o_sunset_radbtn.isChecked():
                return "outdoor_sunset"

        elif self.indoor_chk.isChecked():

            if self.i_day_radbtn.isChecked():
                return "indoor_day"

            elif self.i_night_radbtn.isChecked():
                return "indoor_night"

            elif self.i_club_radbtn.isChecked():
                return "indoor_club"

        return None

    @QtCore.Slot()
    def create(self):
        color_name = self.selected_color()
        color = self.light_colors[color_name]

        self.light_generator.create(color["key"], color["fill"], color["back"])


lights_gui = LightsGUI()
lights_gui.show()
