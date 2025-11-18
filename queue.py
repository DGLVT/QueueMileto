class Node:
    """
    Ein Node (Knoten) speichert ein einzelnes Element der Schlange.
    Jeder Node kennt:
    - seinen Inhalt (data)
    - den nächsten Node (next)
    """
    def __init__(self, data):
        self.data = data
        self.next = None


class Queue:
    """
    Eine eigene Queue (FIFO) Implementierung.
    First In – First Out:
        Das zuerst eingestellte Element wird als erstes entfernt.
    """
    def __init__(self):
        self.head = None  # Zeigt auf das erste Element
        self.tail = None  # Zeigt auf das letzte Element

    def is_empty(self):
        """Prüft, ob die Queue leer ist."""
        return self.head is None

    def enqueue(self, data):
        """Fügt ein neues Element hinten in die Schlange ein."""
        new_node = Node(data)

        # Wenn die Queue leer ist
        if self.is_empty():
            self.head = self.tail = new_node
        else:
            # Neues Element ans Ende hängen
            self.tail.next = new_node
            self.tail = new_node

    def dequeue(self):
        """Entfernt das erste Element der Queue und gibt dessen Daten zurück."""
        if self.is_empty():
            return None

        removed_data = self.head.data
        self.head = self.head.next

        # Falls die Queue jetzt leer ist
        if self.head is None:
            self.tail = None

        return removed_data

    def peek(self):
        """Gibt das erste Element zurück, ohne es zu entfernen."""
        if self.is_empty():
            return None
        return self.head.data

    def __str__(self):
        """Schöne Darstellung der Queue (für Debug)."""
        elements = []
        current = self.head
        while current:
            elements.append(str(current.data))
            current = current.next
        return " <- ".join(elements)


# ---------------------------
# Beispiel-Nutzung der Queue
# ---------------------------

if __name__ == "__main__":
    buchungsschlange = Queue()

    # Neue Buchungen
    buchungsschlange.enqueue("Buchung von Anna")
    buchungsschlange.enqueue("Buchung von Tom")
    buchungsschlange.enqueue("Buchung von Sarah")

    print("Aktuelle Schlange:")
    print(buchungsschlange)

    print("\nNächste Buchung wird verarbeitet:")
    print(buchungsschlange.dequeue())

    print("\nSchlange nach dem Entfernen:")
    print(buchungsschlange)
