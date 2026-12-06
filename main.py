from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.image import Image
import datetime
import os


class BudgetLayout(BoxLayout):
    def __init__(self):
        super().__init__(orientation='vertical', padding=20, spacing=15)

        # LOGO - Mama's Budget
        self.add_widget(Image(source='logo.png', size_hint=(1, 0.25)))

        # Inputs in a grid
        inputs = GridLayout(cols=2, size_hint=(1, 0.25), spacing=10)
        inputs.add_widget(Label(text="Income R:"))
        self.income_input = TextInput(multiline=False, input_filter='float')
        inputs.add_widget(self.income_input)

        inputs.add_widget(Label(text="Expenses R:"))
        self.expenses_input = TextInput(multiline=False, input_filter='float')
        inputs.add_widget(self.expenses_input)

        self.add_widget(inputs)

        btn = Button(text="Calculate", size_hint=(1, 0.15), background_color=(0, 0.6, 1, 1))
        btn.bind(on_press=self.calculate)
        self.add_widget(btn)

        self.result_label = Label(text="", font_size=18, size_hint=(1, 0.2))
        self.add_widget(self.result_label)

        # HISTORY
        self.add_widget(Label(text="HISTORY", font_size=18, bold=True, size_hint=(1, 0.1)))
        self.history_label = Label(text="No history yet", font_size=14, size_hint=(1, 0.3))
        self.add_widget(self.history_label)

        self.load_history()

        clear_btn = Button(text="Clear History", size_hint=(1, 0.1), background_color=(0.8, 0.2, 0.2, 1))
        clear_btn.bind(on_press=self.clear_history)
        self.add_widget(clear_btn)

    def calculate(self, instance):
        if self.income_input.text == "" or self.expenses_input.text == "":
            self.result_label.text = "Please enter both numbers"
            return

        income = float(self.income_input.text)
        expenses = float(self.expenses_input.text)
        balance = income - expenses

        result = "Income: R" + str(income) + "\n"
        result = result + "Expenses: R" + str(expenses) + "\n"
        result = result + "Balance: R" + str(balance) + "\n\n"

        if balance > 0:
            result = result + "You are saving money! Good job!"
        elif balance == 0:
            result = result + "You Broke, period. Try cut costs"
        else:
            result = result + "Overspent. Time to adjust."

        self.result_label.text = result
        self.save_history(income, expenses, balance)

    def save_history(self, income, expenses, balance):
        today = datetime.date.today().strftime("%d %b")
        line = f"{today} - In R{income}, Out R{expenses}, Left R{balance}\n"
        with open("history.txt", "a") as f:
            f.write(line)
        self.load_history()

    def load_history(self):
        if not os.path.exists("history.txt"):
            return
        with open("history.txt", "r") as f:
            lines = f.readlines()
        last_5 = lines[-5:][::-1]
        self.history_label.text = "".join(last_5)

    def clear_history(self, instance):
        if os.path.exists("history.txt"):
            os.remove("history.txt")
        self.history_label.text = "No history yet"


class BudgetApp(App):
    def build(self):
        return BudgetLayout()


BudgetApp().run()