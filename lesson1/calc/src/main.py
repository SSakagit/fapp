from dataclasses import field

import flet as ft

import random
import math

@ft.control
class CalcButton(ft.Button):
    expand: int = field(default_factory=lambda: 1)
    height: int = field(default_factory=lambda: 45)
    style: ft.ButtonStyle = field(
        default_factory=lambda: ft.ButtonStyle(
            padding=ft.Padding.all(0), 
        ))


@ft.control
class DigitButton(CalcButton):
    bgcolor: ft.Colors = ft.Colors.WHITE_24
    color: ft.Colors = ft.Colors.WHITE


@ft.control
class ActionButton(CalcButton):
    bgcolor: ft.Colors = ft.Colors.ORANGE
    color: ft.Colors = ft.Colors.WHITE


@ft.control
class ExtraActionButton(CalcButton):
    bgcolor: ft.Colors = ft.Colors.BLUE_GREY_100
    color: ft.Colors = ft.Colors.BLACK


@ft.control
class CalcApp(ft.Container):
    def __init__(self):
        super().__init__()  
        self.reset()
        self.width = 430
        self.bgcolor = ft.Colors.BLACK
        self.border_radius = ft.BorderRadius.all(20)
        self.padding = 20
        self.result = ft.Text(value="0", size=20, color=ft.Colors.WHITE)
        self.content = ft.Column(
            controls=[
                ft.Row(controls=[self.result], alignment=ft.MainAxisAlignment.END),
                ft.Row(
                    controls=[
                        ExtraActionButton(content="x³",on_click=self.button_clicked),
                        ExtraActionButton(content="x²",on_click=self.button_clicked),
                        ExtraActionButton(content="AC",on_click=self.button_clicked),
                        ExtraActionButton(content="+/-",on_click=self.button_clicked),
                        ExtraActionButton(content="%",on_click=self.button_clicked),
                        ActionButton(content="/",on_click=self.button_clicked),
                    ]
                ),
                ft.Row(
                    controls=[
                        ExtraActionButton(content="³√",on_click=self.button_clicked),
                        ExtraActionButton(content="√",on_click=self.button_clicked),
                        DigitButton(content="7",on_click=self.button_clicked),
                        DigitButton(content="8",on_click=self.button_clicked),
                        DigitButton(content="9",on_click=self.button_clicked),
                        ActionButton(content="*",on_click=self.button_clicked),
                    ]
                ),
                ft.Row(
                    controls=[
                        ExtraActionButton(content="cos",on_click=self.button_clicked),
                        ExtraActionButton(content="x!",on_click=self.button_clicked),
                        DigitButton(content="4",on_click=self.button_clicked),
                        DigitButton(content="5",on_click=self.button_clicked),
                        DigitButton(content="6",on_click=self.button_clicked),
                        ActionButton(content="-",on_click=self.button_clicked),
                    ]
                ),
                ft.Row(
                    controls=[
                        ExtraActionButton(content="sin",on_click=self.button_clicked),
                        ExtraActionButton(content="1/x",on_click=self.button_clicked),
                        DigitButton(content="1",on_click=self.button_clicked),
                        DigitButton(content="2",on_click=self.button_clicked),
                        DigitButton(content="3",on_click=self.button_clicked),
                        ActionButton(content="+",on_click=self.button_clicked),
                    ]
                ),
                ft.Row(
                    controls=[
                        ExtraActionButton(content="sinh",on_click=self.button_clicked),
                        ExtraActionButton(content="Rand",on_click=self.button_clicked),
                        DigitButton(content="0", expand=2,on_click=self.button_clicked),
                        DigitButton(content=".",on_click=self.button_clicked),
                        ActionButton(content="=",on_click=self.button_clicked),
                    ]
                ),
            ]
        )
    def button_clicked(self, e):
        data = e.control.content
        print("Button clicked with data = {data}")
        if self.result.value == "Error" or data == "AC":
            self.result.value = "0"
            self.reset()
        elif data in ("0","1","2","3","4","5","6","7","8","9","."):
            if self.result.value == "0" or self.new_operand:
                self.result.value = data
                self.new_operand = False
            else:
                self.result.value = self.result.value + data

        elif data in ("+","-","*","/"):
            self.result.value = self.calculate(
                self.operand1, float(self.result.value), self.operator
            )
            self.operator = data

            if self.result.value == "Error":
                self.operand1 = "0"
            else:
                self.operand1 = float(self.result.value)
            self.new_operand = True
        elif data in ("="):
            self.result.value = self.calculate(
                self.operand1, float(self.result.value), self.operator
            )
            self.reset()

        elif data in ("%"):
            self.result.value= float(self.result.value) / 100
            self.reset()
        elif data in ("x²"):
            sel = float(self.result.value)
            self.result.value = str(self.format_number(sel ** 2))
            self.reset()
        elif data in ("x³"):
            sel = float(self.result.value)
            self.result.value = str(self.format_number(sel ** 3))
            self.reset()

        elif data in ("³√"):
            sel = float(self.result.value)
            if sel <0:
                self.result.value = "Error"
            else:
                self.result.value = str(self.format_number(sel ** (1 / 3)))
        elif data in ("sin"):
            sel = float(self.result.value)
            self.result.value = str(self.format_number(math.sin(math.radians(sel))))
        elif data in ("cos"):
            sel = float(self.result.value)
            self.result.value = str(self.format_number(math.cos(math.radians(sel))))
        elif data in ("sinh"):
            sel = float(self.result.value)
            self.result.value = str(self.format_number(math.sinh(sel)))
        elif data in ("x!"):
            sel = float(self.result.value)
            if sel < 0 or sel % 1 !=0:
                self.result.value = "Error"
            else:
                fact = 1
                for i in range(1, int(sel) + 1):
                    fact *= i
                    self.result.value = str(self.format_number(fact))
        elif data in ("1/x"):
            sel = float(self.result.value)
            if sel == 0:
                self.result.value = "Error"
            else:
                self.result.value = str(self.format_number(1 / sel))
        elif data in ("Rand"):
            self.result.value = str(self.format_number(random.random()))



        elif data in ("+/-"):
            if float(self.result.value) > 0:
                self.result.value ="-" + str(self.result.value)
            elif float(self.result.value) < 0:
                self.result.value = str(
                    self.format_number(abs(float(self.result.value)))
                )
        elif data in ("√"):
            sel = float(self.result.value)
            if sel < 0:
                self.result.value = "Error"
            else:
                self.result.value = str(self.format_number(sel ** 0.5))
        self.update()
    def format_number(self, num):
        if num % 1 == 0:
            return int(num)
        else:
            return num
    def calculate(self,operand1,operand2,operator):
        if operator == "+":
            return self.format_number(operand1 + operand2)
        elif operator == "-":
            return self.format_number(operand1 - operand2)
        elif operator == "*":
            return self.format_number(operand1 * operand2)
        elif operator == "/":
            if operand2 == 0:
                return "Error"
            else:
                return self.format_number(operand1 / operand2)
    def reset(self):
        self.operator = "+"
        self.operand1 = 0
        self.new_operand = True


def main(page: ft.Page):
    page.title = "Appleの電卓のパクリ"

    calc = CalcApp()

    page.add(calc)


if __name__ == "__main__":
    ft.run(main)