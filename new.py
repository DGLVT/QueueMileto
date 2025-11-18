from dataclasses import dataclass
import tkinter as tk
from tkinter import messagebox


# ------------------------------
#   DATENKLASSE: Booking
# ------------------------------

@dataclass
class Booking:
    """
    Eine Buchung am 3D-Drucker.
    - name: Name der Person / Beschreibung
    - duration: Dauer des Druckauftrags in Minuten
    """
    name: str
    duration: int


# ------------------------------
#   NODE-KLASSE
# ------------------------------

class Node:
    """
    Ein Knoten der verketteten Liste.
    Speichert eine Buchung und zeigt auf den nächsten Knoten.
    """
    def __init__(self, booking: Booking):
        self.booking = booking
        self.next = None


# ------------------------------
#   FIFO QUEUE (Schlange)
# ------------------------------

class Queue:
    """
    FIFO-Queue mit:
    - optionalem Capacity-Limit
    - Wartezeit-Berechnung
    """

    def __init__(self, capacity=None):
        self.head = None
        self.tail = None
        self.capacity = capacity  # None = unendlich
        self.size = 0

    # Basis-Methoden
    def is_empty(self):
        return self.head is None

    def is_full(self):
        return self.capacity is not None and self.size >= self.capacity

    def enqueue(self, booking: Booking):
        """Element hinten anstellen. Gibt True zurück, wenn es geklappt hat."""
        if self.is_full():
            return False

        new_node = Node(booking)

        if self.is_empty():
            self.head = self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

        self.size += 1
        return True

    def dequeue(self):
        """Erstes Element entfernen und zurückgeben."""
        if self.is_empty():
            return None

        removed = self.head
        self.head = removed.next

        if self.head is None:
            self.tail = None

        self.size -= 1
        return removed.booking

    def total_wait_time(self):
        """Gesamte Wartedauer aller Aufträge in Minuten."""
        total = 0
        current = self.head
        while current:
            total += current.booking.duration
            current = current.next
        return total

    def __iter__(self):
        """Erlaubt: for booking in queue: ..."""
        current = self.head
        while current:
            yield current.booking
            current = current.next


# ------------------------------
#   TKINTER GUI
# ------------------------------

class QueueApp:
    def __init__(self, root):
        self.root = root
        self.root.title("3D-Drucker Buchungsverwaltung (FIFO Queue)")

        # Queue mit optionaler Kapazität (z.B. 10 Aufträge)
        self.queue = Queue(capacity=10)

        # --- Eingabebereich ---

        frame_input = tk.Frame(root, padx=10, pady=10)
        frame_input.pack(fill="x")

        tk.Label(frame_input, text="Name / Beschreibung:").grid(row=0, column=0, sticky="w")
        self.entry_name = tk.Entry(frame_input, width=30)
        self.entry_name.grid(row=0, column=1, padx=5, pady=2)

        tk.Label(frame_input, text="Dauer (Minuten):").grid(row=1, column=0, sticky="w")
        self.entry_duration = tk.Entry(frame_input, width=10)
        self.entry_duration.grid(row=1, column=1, padx=5, pady=2, sticky="w")

        btn_add = tk.Button(frame_input, text="Buchung hinzufügen", command=self.add_booking)
        btn_add.grid(row=2, column=0, columnspan=2, pady=5, sticky="we")

        # --- Queue-Anzeige ---

        frame_queue = tk.Frame(root, padx=10, pady=10)
        frame_queue.pack(fill="both", expand=True)

        tk.Label(frame_queue, text="Aktuelle Buchungsschlange (FIFO):").pack(anchor="w")

        self.listbox_queue = tk.Listbox(frame_queue, height=10, width=50)
        self.listbox_queue.pack(fill="both", expand=True, pady=5)

        # --- Info-Bereich ---

        frame_info = tk.Frame(root, padx=10, pady=5)
        frame_info.pack(fill="x")

        self.label_wait_time = tk.Label(frame_info, text="Gesamte Wartezeit: 0 Minuten")
        self.label_wait_time.pack(anchor="w")

        self.label_size = tk.Label(frame_info, text="Anzahl Buchungen: 0 / 10")
        self.label_size.pack(anchor="w")

        # --- Buttons unten ---

        frame_buttons = tk.Frame(root, padx=10, pady=10)
        frame_buttons.pack(fill="x")

        btn_process = tk.Button(frame_buttons, text="Nächste Buchung verarbeiten", command=self.process_next)
        btn_process.pack(side="left", padx=5)

        btn_refresh = tk.Button(frame_buttons, text="Ansicht aktualisieren", command=self.refresh_view)
        btn_refresh.pack(side="left", padx=5)

        btn_quit = tk.Button(frame_buttons, text="Beenden", command=root.quit)
        btn_quit.pack(side="right", padx=5)

        # Initiale Ansicht
        self.refresh_view()

    # ---------------- GUI-Methoden ----------------

    def add_booking(self):
        """Eingaben auslesen und neue Buchung in Queue einfügen."""
        name = self.entry_name.get().strip()
        duration_text = self.entry_duration.get().strip()

        if not name:
            messagebox.showwarning("Eingabe fehlt", "Bitte einen Namen / eine Beschreibung eingeben.")
            return

        if not duration_text.isdigit():
            messagebox.showwarning("Ungültige Dauer", "Bitte eine Dauer in Minuten (ganze Zahl) eingeben.")
            return

        duration = int(duration_text)
        booking = Booking(name=name, duration=duration)

        if not self.queue.enqueue(booking):
            messagebox.showwarning("Queue voll", "Die Queue ist voll – Buchung konnte nicht hinzugefügt werden.")
            return

        # Eingabefelder leeren
        self.entry_name.delete(0, tk.END)
        self.entry_duration.delete(0, tk.END)

        self.refresh_view()

    def process_next(self):
        """Erste Buchung aus der Queue entfernen und anzeigen."""
        booking = self.queue.dequeue()
        if booking is None:
            messagebox.showinfo("Keine Buchung", "Die Queue ist leer.")
        else:
            messagebox.showinfo(
                "Buchung verarbeitet",
                f"Verarbeitet: {booking.name} ({booking.duration} Minuten)"
            )
        self.refresh_view()

    def refresh_view(self):
        """Listbox, Wartezeit und Größe aktualisieren."""
        # Listbox leeren
        self.listbox_queue.delete(0, tk.END)

        # aktuelle Queue eintragen
        position = 1
        for booking in self.queue:
            self.listbox_queue.insert(
                tk.END, f"{position}. {booking.name} – {booking.duration} Minuten"
            )
            position += 1

        # Wartezeit anzeigen
        total = self.queue.total_wait_time()
        self.label_wait_time.config(text=f"Gesamte Wartezeit: {total} Minuten")

        # Größe / Kapazität anzeigen
        cap_text = self.queue.capacity if self.queue.capacity is not None else "∞"
        self.label_size.config(
            text=f"Anzahl Buchungen: {self.queue.size} / {cap_text}"
        )


# ------------------------------
#   STARTPUNKT
# ------------------------------

if __name__ == "__main__":
    root = tk.Tk()
    app = QueueApp(root)
    root.mainloop()
 