from readchar import readkey, key
import sys
from dataclasses import dataclass, field
from decimal import Decimal, InvalidOperation

from src.terminal import Terminal
from src.views.menus import MainMenu, MenuAyuda, MenuCalcularVoltaje, MenuCalcularCorriente, MenuCalcularResistencia, MenuInfo, OhmModel


@dataclass
class Controller:
    menu_stack: list[MainMenu] = field(default_factory=lambda:[MainMenu()])
    kb_val: str = ''
     
    def read_kb(self):
        self.kb_val = readkey()
        
    
    def exec_kb(self):
        value = self.kb_val 
    
        # Traductor de teclas direccionales
        if value in [key.DOWN or 'j']:
            value = 'j'
        elif value in [key.UP or 'k']:
            value = 'k' 
        elif value in [key.LEFT or 'h']:
            value = 'h'
        elif value in [key.RIGHT or 'l']:
            value = 'l'

        menu = self.menu_stack[-1]
        dispatch = {
                'j': menu.cursor.mover_abajo,
                'k': menu.cursor.mover_arriba,
                'l': self.add_menu,
                'h': self.delete_menu,
                'q': self.quit,
                '?': self.help_menu
                }
        if value in dispatch:
            cursor = menu.cursor
            dispatch[value]()
        else:
            print("opcion inválida")
        print(value)

    def help_menu(self):
        if isinstance(self.menu_stack[-1], MenuAyuda):
            return 0
        else:
            self.menu_stack.append(MenuAyuda())

    @staticmethod
    def is_Decimal(value):
        try:
            Decimal(value)
            return True
        except InvalidOperation:
            return False

    def edit_value(self, cursor_edit_position: tuple[int, int], edit_obj: object, edit_param: str):
        Terminal.mostrar_cursor()
        Terminal.mover_cursor(cursor_edit_position[0], cursor_edit_position[1])
        Terminal.erase_line()
        value = input()
        
        if Controller.is_Decimal(value):
            valor_a_ingresar = Decimal(value)
            setattr(edit_obj, edit_param, valor_a_ingresar)
            edit_obj.edited_value = True
        else:
            print("valor inválido")

    def add_menu(self):
        menu = self.menu_stack[-1]
        cursor_rel_pos = menu.cursor.rel_posicionY
        opt = menu.opt_str_list[cursor_rel_pos]
        idmenu = opt[0]

        match idmenu:
            case "1.":
                self.menu_stack.append(MenuCalcularVoltaje())
            case "1.1.":
                self.edit_value(cursor_edit_position=(4,27), edit_obj=menu.modelo.corriente, edit_param="valor")
                self.menu_stack[-1].edited_value = True
            case "1.2.":
                self.edit_value(cursor_edit_position=(5, 27), edit_obj=menu.modelo.resistencia, edit_param="valor")
                self.menu_stack[-1].edited_value = True
            case "1.3.":
                self.menu_stack[-1].edited_value = False
                menu.modelo.calcular(self.menu_stack[-1].main_param)
            case "2.":
                self.menu_stack.append(MenuCalcularCorriente())    
            case "2.1.":
                self.edit_value(cursor_edit_position=(4, 27), edit_obj=menu.modelo.voltaje, edit_param="valor")
                self.menu_stack[-1].edited_value = True
            case "2.2.":
                self.edit_value(cursor_edit_position=(5,27), edit_obj=menu.modelo.resistencia, edit_param="valor")
                self.menu_stack[-1].edited_value = True
            case "2.3.": 
                self.menu_stack[-1].edited_value = False
                menu.modelo.calcular(self.menu_stack[-1].main_param)
            case "3.":
                self.menu_stack.append(MenuCalcularResistencia())    
            case "3.1.":                
                self.menu_stack[-1].edited_value = True
                self.edit_value(cursor_edit_position=(4,27), edit_obj=menu.modelo.voltaje, edit_param="valor")
            case "3.2.":
                self.menu_stack[-1].edited_value = True
                self.edit_value(cursor_edit_position=(5,27), edit_obj=menu.modelo.corriente, edit_param="valor")
            case "3.3.":
                self.menu_stack[-1].edited_value = False
                menu.modelo.calcular(self.menu_stack[-1].main_param)
            case "4.":
                self.menu_stack.append(MenuInfo())
            case "5.":
                self.menu_stack.append(MenuAyuda()) 

    def gestionar_menu(self): 
        Terminal.reiniciar_pantalla()
        Terminal.ocultar_cursor()
        self.menu_stack[-1].render()

    def delete_menu(self):
        cantidad_menus = len(self.menu_stack)
        if cantidad_menus > 1:
            print(f"Longitud menús: {cantidad_menus}")
            self.menu_stack.pop()

    def quit(self):
        tmp = input("\n¿Salir del programa? (y/N): ")
        if tmp == 'y' or tmp == 'Y':
            Terminal.mostrar_cursor()
            sys.exit()
