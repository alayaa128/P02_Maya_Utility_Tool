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

    def create(self):
        light_grp = []
        keylight = self.create_keylight()
        fillight = self.create_fillight()
        backlight = self.create_backlight
        light_grp.append(keylight)
        light_grp.append(fillight)
        light_grp.append(backlight)
        scene_lights_grp = cmds.group(light_grp, name="Scene lights")

        return scene_lights_grp

    def create_keylight(self):
        keylight = cmds.spotLight(name="keylight", intensity=10000.0, rgb=[0.99, 0.99, 0.01], decayRate=2, penumbra=4.6, coneAngle=87.6, useRayTraceShadows=True, position=[124, 44, 31], rotation=[-21, 69, 0])

        return keylight

    def create_fillight(self):
        fillight = cmds.spotLight(name="fillight", intensity=7000.0, rgb=[0.99, 0.99, 0.01], decayRate=2, penumbra=4.6, coneAngle=87.6, useRayTraceShadows=True, position=[-184, 39, 31], rotation=[-18, -58, 0])

        return fillight

    def create_backlight(self):
        backlight = cmds.directionalLight(name="backlight", intensity=3.0, rgb=[0.99, 0.99, 0.01], rotation=[-17.4, 0, 0])

        return backlight


def get_main_maya_win():
    main_win = omui.MQtUtil.mainWindow()
    return wrapInstance(int(main_win), QtWidgets.QWidget)


class LightsGUI(QtWidgets.QDialog):

    def __init__(self):
        super().__init__(parent=get_main_maya_win())
        self.light_generator = Lights()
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

    @QtCore.Slot()
    def create(self):
        self.light_generator.create()


lights_gui = LightsGUI()
lights_gui.show()
