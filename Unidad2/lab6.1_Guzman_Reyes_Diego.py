
import tkinter as tk
from tkinter import ttk
from tkinter.scrolledtext import ScrolledText
from datetime import datetime


# BASE CLASS
class Device:
    def turn_on(self):
        raise NotImplementedError("Implement turn_on()")

    def turn_off(self):
        raise NotImplementedError("Implement turn_off()")


# DEVICE CLASSES
class Light(Device):
    def turn_on(self):
        return "Light turned on: the room is illuminated."

    def turn_off(self):
        return "Light turned off: the room is dark."


class Fan(Device):
    def turn_on(self):
        return "Fan turned on: the blades are spinning."

    def turn_off(self):
        return "Fan turned off: the blades have stopped."


class Speaker(Device):
    def turn_on(self):
        return "Speaker turned on: ready to play music."

    def turn_off(self):
        return "Speaker turned off: audio disabled."

class SmartTV(Device):
    def turn_on(self):
        return "Smart TV turned on: displaying the home screen."

    def turn_off(self):
        return "Smart TV turned off: entering standby mode."

class PolymorphicAppTemplate(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("OOP Lab: Polymorphic Devices")
        self.geometry("560x580")
        self.resizable(False, False)

        # Register devices here
        self.items = {
            "Light": Light(),
            "Fan": Fan(),
            "Speaker": Speaker(),
            "Smart TV": SmartTV(),
        }

        self._build_interface()

    def _build_interface(self):
        # Header
        lbl_header = tk.Label(
            self,
            text="POLYMORPHIC DEVICES",
            font=("Arial", 16, "bold"),
            fg="#2c3e50"
        )
        lbl_header.pack(pady=15)

        # Device selection
        group_box = tk.LabelFrame(
            self,
            text=" Select a Device ",
            font=("Arial", 10, "bold"),
            padx=15,
            pady=10
        )
        group_box.pack(fill="x", padx=20, pady=5)

        first_key = next(iter(self.items))
        self.selected_key = tk.StringVar(
            master=self,
            value=first_key
        )

        for key in self.items:
            rb = ttk.Radiobutton(
                group_box,
                text=key,
                value=key,
                variable=self.selected_key
            )
            rb.pack(anchor="w", pady=3)

        # Action buttons
        button_frame = tk.Frame(self)
        button_frame.pack(pady=15)

        btn_on = tk.Button(
            button_frame,
            text="TURN ON",
            command=self._handle_turn_on,
            bg="#27ae60",
            fg="white",
            font=("Arial", 10, "bold"),
            width=15,
            cursor="hand2",
            pady=8
        )
        btn_on.pack(side="left", padx=8)

        btn_off = tk.Button(
            button_frame,
            text="TURN OFF",
            command=self._handle_turn_off,
            bg="#c0392b",
            fg="white",
            font=("Arial", 10, "bold"),
            width=15,
            cursor="hand2",
            pady=8
        )
        btn_off.pack(side="left", padx=8)

        # Latest result
        self.lbl_output = tk.Label(
            self,
            text="Select a device and click an action.",
            font=("Arial", 10),
            bg="#ecf0f1",
            fg="#34495e",
            relief="groove",
            height=3,
            wraplength=490
        )
        self.lbl_output.pack(fill="x", padx=20, pady=5)

        # Activity log
        log_frame = tk.LabelFrame(
            self,
            text=" Activity Log ",
            font=("Arial", 10, "bold"),
            padx=10,
            pady=10
        )
        log_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=(10, 20)
        )

        self.activity_log = ScrolledText(
            log_frame,
            height=8,
            font=("Arial", 10),
            wrap=tk.WORD,
            state=tk.DISABLED
        )
        self.activity_log.pack(fill="both", expand=True)

    def _handle_turn_on(self):
        chosen_key = self.selected_key.get()
        active_device = self.items[chosen_key]

        # Polymorphism: each device implements turn_on()
        message = active_device.turn_on()

        self._display_result(chosen_key, message)

    def _handle_turn_off(self):
        chosen_key = self.selected_key.get()
        active_device = self.items[chosen_key]

        # Polymorphism: each device implements turn_off()
        message = active_device.turn_off()

        self._display_result(chosen_key, message)

    def _display_result(self, device_name, message):
        self.lbl_output.config(text=message)

        timestamp = datetime.now().strftime("%H:%M:%S")
        entry = f"[{timestamp}] {device_name}: {message}\n"

        # Temporarily enable editing to append the entry
        self.activity_log.config(state=tk.NORMAL)
        self.activity_log.insert(tk.END, entry)
        self.activity_log.config(state=tk.DISABLED)

        # Scroll to the latest entry
        self.activity_log.see(tk.END)


if __name__ == "__main__":
    app = PolymorphicAppTemplate()
    app.mainloop()