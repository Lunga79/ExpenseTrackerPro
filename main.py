import os
import sys

from kivy.app import App
from kivy.lang import Builder
from kivy.uix.screenmanager import Screen

from database import init_db

from services.auth_service import *
from services.expense_service import *
from services.analytics_service import *
from services.ai_prediction import *

from utils.chart import show_chart
from utils.export import export_excel


def resource_path(relative_path):

    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)


class LoginScreen(Screen):

    def login(self):

        user = login(
            self.ids.username.text,
            self.ids.password.text
        )

        if user:

            App.get_running_app().user = user

            self.manager.current = "dashboard"

        else:

            self.ids.username.text = "Invalid Login"


class RegisterScreen(Screen):

    def register(self):

        try:

            success = register(
                self.ids.username.text,
                self.ids.password.text,
                self.ids.currency.text,
                float(self.ids.budget.text)
            )

            if success:

                self.manager.current = "login"

            else:

                self.ids.username.text = "User Exists"

        except:

            self.ids.username.text = "Registration Failed"


class DashboardScreen(Screen):

    def on_enter(self):

        pass


    def refresh(self):

        user = App.get_running_app().user

        total = total_spent(user[0])

        balance = user[4] - total

        ai = predict_spending(user[0], user[4])

        advice = ""

        if total > user[4]:

            advice = "⚠ You exceeded your budget"

        elif total > user[4] * 0.8:

            advice = "⚠ Warning: Near budget limit"

        else:

            advice = "✔ Spending is under control"

        self.ids.info.text = (
            f"Currency: {user[3]}\n"
            f"Budget: {user[4]}\n"
            f"Spent: {total}\n"
            f"Balance: {balance}\n\n"
            f"{advice}\n\n"
            f"{ai}"
        )

        self.ids.budget_label.text = f"{user[3]} {user[4]:.2f}"

        self.ids.spent_label.text = f"{user[3]} {total:.2f}"

        self.ids.balance_label.text = f"{user[3]} {balance:.2f}"

        self.view_expenses()


    def change_budget(self):

        try:

            new_budget = float(self.ids.new_budget_input.text)

            if new_budget < 0:

                self.ids.info.text = "Budget cannot be negative"

                return

            app = App.get_running_app()

            user_list = list(app.user)

            user_list[4] = new_budget

            app.user = tuple(user_list)

            self.ids.new_budget_input.text = ""

            self.refresh()

            self.ids.info.text = "Budget updated successfully!"

        except ValueError:

            self.ids.info.text = "Please enter a valid number"


    def add_expense(self):

        try:

            category = self.ids.category.text
            amount = float(self.ids.amount.text)
            date = self.ids.date.text

            if category == "" or date == "":

                self.ids.info.text = "Fill all fields"

                return

            add_expense(
                App.get_running_app().user[0],
                category,
                amount,
                date
            )

            self.clear_fields()

            self.refresh()

            self.view_expenses()

        except:

            self.ids.info.text = "Invalid expense data"


    def update_expense(self):

        try:

            expense_id = int(self.ids.expense_id.text)

            update_expense(
                expense_id,
                self.ids.category.text,
                float(self.ids.amount.text),
                self.ids.date.text
            )

            self.clear_fields()

            self.refresh()

            self.view_expenses()

        except:

            self.ids.info.text = "Update failed"


    def delete_expense(self):

        try:

            delete_expense(
                int(self.ids.expense_id.text)
            )

            self.clear_fields()

            self.refresh()

            self.view_expenses()

        except:

            self.ids.info.text = "Delete failed"


    def view_expenses(self):

        data = get_expenses(
            App.get_running_app().user[0]
        )

        text = ""

        if not data:

            text = "No expenses found"

        else:

            for d in data:

                text += (
                    f"ID:{d[0]} | "
                    f"{d[1]} | "
                    f"{d[2]} | "
                    f"{d[3]}\n"
                )

        self.ids.expenses.text = text


    def analytics(self):

        user = App.get_running_app().user

        data = category_summary(user[0])

        total = total_spent(user[0])

        show_chart(
            data,
            total,
            user[4]
        )


    def export_data(self):

        file = export_excel(
            App.get_running_app().user[0]
        )

        self.ids.info.text = f"Exported: {file}"


    def clear_fields(self):

        self.ids.expense_id.text = ""
        self.ids.category.text = ""
        self.ids.amount.text = ""
        self.ids.date.text = ""


class ExpenseApp(App):

    def build(self):

        init_db()

        return Builder.load_file(
            resource_path("ui.kv")
        )


if __name__ == "__main__":

    ExpenseApp().run()
