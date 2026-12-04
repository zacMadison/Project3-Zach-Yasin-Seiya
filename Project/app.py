import tkinter as tk
from tkinter import ttk, messagebox
from A_Star import a_star
import setup

'''
Class RouteFinderUI(ttk.Frame):
    This class sets up the user interface for our algorithm and was written using AI.

###
AI CODE
Agent Name: Claude
Model: Sonnet 5.5
Use: The following code was written by claude to make a UI to allow the user to choose the start and destination cities and
     then see the path that the algorithm found
###
'''

MODES = {
    "distance": ("Shortest distance", "miles"),
    "time": ("Shortest time", "hours"),
}

class RouteFinderUI(ttk.Frame):
    def __init__(self, master, cities, route):
        super().__init__(master, padding=16)
        self.cities = list(cities)
        self.find_route = route

        self.start_var = tk.StringVar()
        self.dest_var = tk.StringVar()
        self.mode_var = tk.StringVar(value="distance")
        self.status_var = tk.StringVar(value="Choose a start and destination.")

        self._build_widgets()
        self.grid(sticky="nsew")
        master.columnconfigure(0, weight=1)
        master.rowconfigure(0, weight=1)

    # ------------------------------------------------------------------ layout
    def _build_widgets(self):
        self.columnconfigure(0, weight=1)
        self.rowconfigure(2, weight=1)

        # Inputs
        inputs = ttk.LabelFrame(self, text="Route Options", padding=12)
        inputs.grid(row=0, column=0, sticky="ew")
        inputs.columnconfigure(1, weight=1)

        ttk.Label(inputs, text="Start:").grid(row=0, column=0, sticky="w", pady=4)
        ttk.Combobox(
            inputs, textvariable=self.start_var, values=self.cities, state="readonly"
        ).grid(row=0, column=1, sticky="ew", padx=(8, 0), pady=4)

        ttk.Label(inputs, text="Destination:").grid(row=1, column=0, sticky="w", pady=4)
        ttk.Combobox(
            inputs, textvariable=self.dest_var, values=self.cities, state="readonly"
        ).grid(row=1, column=1, sticky="ew", padx=(8, 0), pady=4)

        ttk.Label(inputs, text="Search by:").grid(row=2, column=0, sticky="w", pady=4)
        mode_frame = ttk.Frame(inputs)
        mode_frame.grid(row=2, column=1, sticky="w", padx=(8, 0), pady=4)
        for value, (label, _unit) in MODES.items():
            ttk.Radiobutton(
                mode_frame, text=label, value=value, variable=self.mode_var
            ).pack(side="left", padx=(0, 16))

        # Buttons
        buttons = ttk.Frame(self)
        buttons.grid(row=1, column=0, sticky="ew", pady=10)
        ttk.Button(buttons, text="Find Route", command=self.run).pack(side="left")
        ttk.Button(buttons, text="Swap", command=self.swap).pack(side="left", padx=6)
        ttk.Button(buttons, text="Clear", command=self.clear).pack(side="left")

        # Results
        results = ttk.LabelFrame(self, text="Results", padding=8)
        results.grid(row=2, column=0, sticky="nsew")
        results.columnconfigure(0, weight=1)
        results.rowconfigure(1, weight=1)

        self.summary_label = ttk.Label(
            results, text="", font=("TkDefaultFont", 11, "bold")
        )
        self.summary_label.grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 6))

        self.tree = ttk.Treeview(
            results, columns=("stop", "city", "road"), show="headings", height=10
        )
        self.tree.heading("stop", text="Stop #")
        self.tree.heading("city", text="Location")
        self.tree.heading("road", text="Road Taken")
        self.tree.column("stop", width=70, anchor="center")
        self.tree.column("city", width=200)
        self.tree.column("road", width=150)
        self.tree.grid(row=1, column=0, sticky="nsew")

        scrollbar = ttk.Scrollbar(results, orient="vertical", command=self.tree.yview)
        scrollbar.grid(row=1, column=1, sticky="ns")
        self.tree.configure(yscrollcommand=scrollbar.set)

        # Status bar
        ttk.Label(self, textvariable=self.status_var, relief="sunken", anchor="w").grid(
            row=3, column=0, sticky="ew", pady=(10, 0)
        )

    # ----------------------------------------------------------------- actions
    def run(self):
        start, dest = self.start_var.get(), self.dest_var.get()
        mode = self.mode_var.get()
        mode_label, unit = MODES[mode]

        if not start or not dest:
            messagebox.showwarning("Missing input", "Pick both a start and a destination.")
            return
        if start == dest:
            messagebox.showinfo("Same location", "Start and destination are the same.")
            return

        try:
            result = self.find_route(start, dest, mode)
        except Exception as exc:  # show errors from your algorithm instead of crashing
            messagebox.showerror("Error", f"The route search failed:\n{exc}")
            return

        self._clear_results()

        if not result or not result[0]:
            self.summary_label.config(text=f"No route found from {start} to {dest}.")
            self.status_var.set("No route found.")
            return

        path, total = result[0], result[1]
        roads = result[2] if len(result) > 2 else []
        for i, city in enumerate(path):
            if i > 0 and i - 1 < len(roads):
                road = roads[i - 1]
            else:
                road = "-"
            self.tree.insert("", "end", values=(i + 1, city, road))

        total_text = f"{total:,.2f}" if isinstance(total, (int, float)) else str(total)
        self.summary_label.config(
            text=f"{start} -> {dest}   |   Total: {total_text} {unit}   |   "
            f"Number of Cities: {len(path)}"
        )
        self.status_var.set(f"Route found ({mode_label.lower()}).")

    def swap(self):
        start, dest = self.start_var.get(), self.dest_var.get()
        self.start_var.set(dest)
        self.dest_var.set(start)

    def clear(self):
        self.start_var.set("")
        self.dest_var.set("")
        self.mode_var.set("distance")
        self._clear_results()
        self.status_var.set("Choose a start and destination.")

    def _clear_results(self):
        self.summary_label.config(text="")
        for item in self.tree.get_children():
            self.tree.delete(item)


if __name__ == "__main__":

    def find_route(start:str, destination:str, mode:str) -> (list, int, list):
        return a_star(setup.create_graph(), start, destination, mode)

    root = tk.Tk()
    root.title("Route Finder")
    root.geometry("700x500")
    root.minsize(400, 380)
    RouteFinderUI(
        root,
        cities=["New York City, NY", "Buffalo, NY", "Rochester, NY", "Albany, NY",
        "Syracuse, NY", "Jamestown, NY", "Newburgh, NY", "Plattsburgh, NY",
        "Watertown, NY", "Binghamton, NY", "Massena, NY", "Cortland, NY",
        "Dansville, NY", "Saratoga Springs, NY", "Levittown, NY",
        "Pittsburgh, PA", "Allentown, PA", "Philadelphia, PA", "York, PA",
        "Harrisburg, PA", "Altoona, PA", "State College, PA", "Norristown, PA",
        "Scranton, PA", "Williamsport, PA", "Erie, PA", "Wilkes-Barre, PA",
        "Bedford, PA", "New Castle, PA",
        "Newark, NJ", "Jersey City, NJ", "Trenton, NJ",
        "Cape May, NJ", "Atlantic City, NJ", "Woodbury, NJ",
        "Vineland, NJ", "Newton, NJ", "Milford, NJ", "Phillipsburg, NJ",
        "Lakewood, NJ", "Mays Landing, NJ", "Hackensack, NJ"],
        route=find_route,
    )
    root.mainloop()

'''
###
End AI CODE Block
###
'''