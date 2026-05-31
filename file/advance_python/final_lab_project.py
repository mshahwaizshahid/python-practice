import tkinter as tk
from tkinter import ttk
import random
import time
import threading

# ---------------- NODE CLASS ---------------- #
class Node:
    def __init__(self, node_id):
        self.id = node_id
        self.alive = True
        self.partitioned = False
        self.load = random.randint(20, 40)
        self.leader = False

# ---------------- MAIN DASHBOARD ---------------- #
class ClusterDashboard:
    def __init__(self, root):
        self.root = root
        self.root.title("Distributed Cluster Health & Failover Dashboard")
        self.root.geometry("1100x700")
        self.root.configure(bg="#f4f6f8")

        self.nodes = [Node(i) for i in range(5)]
        self.nodes[0].leader = True

        self.create_ui()
        self.refresh_ui()

    # ---------------- UI ---------------- #
    def create_ui(self):
        # Header
        header = tk.Label(
            self.root,
            text="Distributed Cluster Health & Failover Dashboard",
            font=("Segoe UI", 20, "bold"),
            bg="#f4f6f8"
        )
        header.pack(pady=10)

        sub = tk.Label(
            self.root,
            text="Consensus: Simplified Raft-Inspired Leader Election",
            font=("Segoe UI", 10),
            fg="#1f6aa5",
            bg="#f4f6f8"
        )
        sub.pack()

        # Main Layout
        main_frame = tk.Frame(self.root, bg="#f4f6f8")
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)

        # Cluster View
        cluster_label = tk.Label(
            main_frame, text="Cluster Topology",
            font=("Segoe UI", 14, "bold"), bg="#f4f6f8"
        )
        cluster_label.grid(row=0, column=0, sticky="w")

        self.cluster_frame = tk.Frame(main_frame, bg="#f4f6f8")
        self.cluster_frame.grid(row=1, column=0, pady=10)

        self.node_frames = []
        for i in range(5):
            frame = tk.Frame(
                self.cluster_frame, bg="white",
                width=180, height=160, relief=tk.RIDGE, bd=1
            )
            frame.grid(row=0, column=i, padx=10)
            frame.pack_propagate(False)
            self.node_frames.append(frame)

        # Control Panel
        control_frame = tk.LabelFrame(
            main_frame, text="Controls",
            font=("Segoe UI", 12, "bold"),
            bg="#f4f6f8"
        )
        control_frame.grid(row=2, column=0, pady=10, sticky="w")

        ttk.Button(control_frame, text="Fail Node",
                   command=self.fail_node).grid(row=0, column=0, padx=10, pady=5)

        ttk.Button(control_frame, text="Network Partition",
                   command=self.partition_node).grid(row=0, column=1, padx=10, pady=5)

        ttk.Button(control_frame, text="Recover Node",
                   command=self.recover_node).grid(row=0, column=2, padx=10, pady=5)

        # Logs
        log_frame = tk.LabelFrame(
            main_frame, text="System Logs",
            font=("Segoe UI", 12, "bold"),
            bg="#f4f6f8"
        )
        log_frame.grid(row=3, column=0, sticky="we", pady=10)

        self.log_box = tk.Text(log_frame, height=8, font=("Consolas", 10))
        self.log_box.pack(fill=tk.BOTH, padx=10, pady=5)

    # ---------------- UI REFRESH ---------------- #
    def refresh_ui(self):
        for i, node in enumerate(self.nodes):
            frame = self.node_frames[i]
            for w in frame.winfo_children():
                w.destroy()

            # Status
            if not node.alive:
                status, color = "FAILED", "red"
            elif node.partitioned:
                status, color = "PARTITIONED", "orange"
            else:
                status, color = "ALIVE", "green"

            tk.Label(frame, text=f"Node {node.id}",
                     font=("Segoe UI", 12, "bold"),
                     bg="white").pack(pady=5)

            tk.Label(frame, text=status,
                     fg=color, bg="white",
                     font=("Segoe UI", 10, "bold")).pack()

            # Load bar
            ttk.Label(frame, text="Load", background="white").pack(pady=(5, 0))
            bar = ttk.Progressbar(frame, value=node.load, maximum=100, length=120)
            bar.pack()

            tk.Label(frame, text=f"{node.load}%",
                     bg="white").pack()

            if node.leader:
                tk.Label(frame, text="LEADER",
                         fg="white", bg="#1f6aa5",
                         font=("Segoe UI", 9, "bold"),
                         padx=6, pady=2).pack(pady=5)

    # ---------------- LOGGING ---------------- #
    def log(self, msg):
        self.log_box.insert(tk.END, f"{time.strftime('%H:%M:%S')} - {msg}\n")
        self.log_box.see(tk.END)

    # ---------------- FAIL NODE ---------------- #
    def fail_node(self):
        alive = [n for n in self.nodes if n.alive]
        if len(alive) <= 1:
            self.log("⚠ Cannot fail more nodes")
            return

        node = random.choice(alive)
        node.alive = False
        node.partitioned = False
        node.load = 0

        self.log(f"❌ Node {node.id} FAILED")

        if node.leader:
            self.log("⚠ Leader failed → consensus election")
            self.elect_leader()

        self.redistribute_load()
        self.refresh_ui()

    # ---------------- PARTITION ---------------- #
    def partition_node(self):
        candidates = [n for n in self.nodes if n.alive and not n.partitioned]
        if not candidates:
            self.log("ℹ No node available for partition")
            return

        node = random.choice(candidates)
        node.partitioned = True
        node.load = 0

        self.log(f"🔌 Network partition on Node {node.id}")
        self.redistribute_load()
        self.refresh_ui()

    # ---------------- LEADER ELECTION ---------------- #
    def elect_leader(self):
        for n in self.nodes:
            n.leader = False

        alive = [n for n in self.nodes if n.alive and not n.partitioned]
        if alive:
            alive[0].leader = True
            self.log(f"✅ Node {alive[0].id} elected as NEW LEADER")

    # ---------------- LOAD BALANCE ---------------- #
    def redistribute_load(self):
        active = [n for n in self.nodes if n.alive and not n.partitioned]
        for n in active:
            n.load = random.randint(30, 70)

        self.log("🔄 Load re-balanced")

    # ---------------- RECOVERY ---------------- #
    def recover_node(self):
        failed = [n for n in self.nodes if not n.alive or n.partitioned]
        if not failed:
            self.log("ℹ No node to recover")
            return

        node = random.choice(failed)
        self.log(f"♻ Recovering Node {node.id} (2s)")
        threading.Thread(target=self.recovery_process, args=(node,)).start()

    def recovery_process(self, node):
        time.sleep(2)
        node.alive = True
        node.partitioned = False
        node.load = random.randint(20, 40)
        self.log(f"✅ Node {node.id} RECOVERED")
        self.redistribute_load()
        self.refresh_ui()

# ---------------- RUN ---------------- #
if __name__ == "__main__":
    root = tk.Tk()
    app = ClusterDashboard(root)
    root.mainloop()
