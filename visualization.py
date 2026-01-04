"""
GUI VISUALIZER FOR CONVEX HULL ALGORITHMS PERFORMANCE ANALYSIS
Author: [Your Name]
Course: Algorithm Analysis and Design - BTU
Date: [Date]

Description:
This module provides a graphical user interface for visualizing and comparing
the performance of Brute Force and Graham Scan algorithms for Convex Hull problem.
"""


import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk
from matplotlib.figure import Figure
import numpy as np

class PerformanceAnalysisGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Kapalı Çevrim Algoritmaları Performans Analizi")
        self.root.geometry("1400x900")
        
        # Varsayılan veriler
        self.test_sizes = [10, 50, 100, 200, 500, 1000]
        self.brute_force_times = [0.0001, 0.0019, 0.0121, 0.0387, None, None]
        self.graham_scan_times = [0.000012, 0.000054, 0.000085, 0.000165, 0.000422, 0.000972]
        
        self.setup_ui()
        self.plot_graphs()
        
    def setup_ui(self):
        # Ana frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Başlık
        title_label = ttk.Label(main_frame, text="Performans Analizi Aracı", 
                               font=("Arial", 18, "bold"))
        title_label.grid(row=0, column=0, columnspan=2, pady=10)
        
        # Sol panel - Veri girişi
        left_frame = ttk.LabelFrame(main_frame, text="Veri Yönetimi", padding="10")
        left_frame.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), padx=5)
        
        # Tablo başlıkları
        headers = ["Nokta Sayısı", "Brute Force (s)", "Graham Scan (s)"]
        for i, header in enumerate(headers):
            ttk.Label(left_frame, text=header, font=("Arial", 10, "bold")).grid(
                row=0, column=i, padx=5, pady=5)
        
        # Veri giriş alanları
        self.entries = []
        for i in range(6):
            row_entries = []
            
            # Nokta sayısı
            size_entry = ttk.Entry(left_frame, width=10)
            size_entry.insert(0, str(self.test_sizes[i]))
            size_entry.grid(row=i+1, column=0, padx=5, pady=2)
            
            # Brute Force zamanı
            bf_entry = ttk.Entry(left_frame, width=15)
            bf_value = self.brute_force_times[i] if self.brute_force_times[i] is not None else ""
            bf_entry.insert(0, str(bf_value))
            bf_entry.grid(row=i+1, column=1, padx=5, pady=2)
            
            # Graham Scan zamanı
            gs_entry = ttk.Entry(left_frame, width=15)
            gs_entry.insert(0, str(self.graham_scan_times[i]))
            gs_entry.grid(row=i+1, column=2, padx=5, pady=2)
            
            row_entries = [size_entry, bf_entry, gs_entry]
            self.entries.append(row_entries)
        
        # Butonlar
        button_frame = ttk.Frame(left_frame)
        button_frame.grid(row=7, column=0, columnspan=3, pady=15)
        
        ttk.Button(button_frame, text="Grafikleri Güncelle", 
                  command=self.update_graphs).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Verileri Sıfırla", 
                  command=self.reset_data).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Grafikleri Kaydet", 
                  command=self.save_graphs).pack(side=tk.LEFT, padx=5)
        
        # İstatistikler
        stats_frame = ttk.LabelFrame(left_frame, text="İstatistikler", padding="10")
        stats_frame.grid(row=8, column=0, columnspan=3, pady=10, sticky=(tk.W, tk.E))
        
        self.stats_text = tk.Text(stats_frame, height=10, width=40, font=("Courier", 9))
        self.stats_text.pack(fill=tk.BOTH, expand=True)
        
        # Sağ panel - Grafikler
        right_frame = ttk.Frame(main_frame)
        right_frame.grid(row=1, column=1, sticky=(tk.W, tk.E, tk.N, tk.S), padx=5)
        
        # Matplotlib figure
        self.fig = Figure(figsize=(12, 8), dpi=100)
        self.canvas = FigureCanvasTkAgg(self.fig, master=right_frame)
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        
        # Toolbar
        toolbar = NavigationToolbar2Tk(self.canvas, right_frame)
        toolbar.update()
        
        # Grid ağırlıkları
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=3)
        main_frame.rowconfigure(1, weight=1)
        
    def read_data(self):
        """Girilen verileri oku"""
        try:
            test_sizes = []
            brute_force_times = []
            graham_scan_times = []
            
            for row in self.entries:
                size = int(row[0].get())
                test_sizes.append(size)
                
                bf_val = row[1].get().strip()
                brute_force_times.append(float(bf_val) if bf_val else None)
                
                gs_val = row[2].get().strip()
                graham_scan_times.append(float(gs_val) if gs_val else None)
            
            self.test_sizes = test_sizes
            self.brute_force_times = brute_force_times
            self.graham_scan_times = graham_scan_times
            return True
        except ValueError as e:
            messagebox.showerror("Hata", f"Geçersiz veri girişi: {str(e)}")
            return False
    
    def plot_graphs(self):
        """Grafikleri çiz"""
        self.fig.clear()
        
        # 1. Normal Ölçek
        ax1 = self.fig.add_subplot(1, 2, 1)
        
        # Brute Force (geçerli veriler)
        bf_valid_sizes = [s for i, s in enumerate(self.test_sizes) 
                         if self.brute_force_times[i] is not None]
        bf_valid_times = [t for t in self.brute_force_times if t is not None]
        
        if bf_valid_sizes:
            ax1.plot(bf_valid_sizes, bf_valid_times, 'r-', label='Brute Force (O(N³))', 
                    marker='o', linewidth=3, markersize=10, 
                    markerfacecolor='white', markeredgewidth=2)
            
            # Pratik sınır
            if bf_valid_sizes:
                max_bf_size = max(bf_valid_sizes)
                ax1.axvline(x=max_bf_size, color='red', linestyle='--', alpha=0.5, 
                           label=f'Brute Force Pratik Sınırı (N={max_bf_size})')
        
        # Graham Scan
        gs_valid_sizes = [s for i, s in enumerate(self.test_sizes) 
                         if self.graham_scan_times[i] is not None]
        gs_valid_times = [t for t in self.graham_scan_times if t is not None]
        
        if gs_valid_sizes:
            ax1.plot(gs_valid_sizes, gs_valid_times, 'b-', label='Graham Scan (O(N log N))', 
                    marker='s', linewidth=3, markersize=10, 
                    markerfacecolor='white', markeredgewidth=2)
        
        ax1.set_xlabel('Nokta Sayısı (N)', fontsize=12, fontweight='bold')
        ax1.set_ylabel('Çalışma Süresi (saniye)', fontsize=12, fontweight='bold')
        ax1.set_title('Normal Ölçek', fontsize=14, fontweight='bold')
        ax1.grid(True, alpha=0.3, linestyle='--')
        ax1.legend(fontsize=10, loc='upper left')
        
        # 2. Logaritmik Ölçek
        ax2 = self.fig.add_subplot(1, 2, 2)
        
        if bf_valid_sizes:
            ax2.plot(bf_valid_sizes, bf_valid_times, 'r-', label='Brute Force (O(N³))', 
                    marker='o', linewidth=3, markersize=10, 
                    markerfacecolor='white', markeredgewidth=2)
        
        if gs_valid_sizes:
            ax2.plot(gs_valid_sizes, gs_valid_times, 'b-', label='Graham Scan (O(N log N))', 
                    marker='s', linewidth=3, markersize=10, 
                    markerfacecolor='white', markeredgewidth=2)
        
        ax2.set_xscale('log')
        ax2.set_yscale('log')
        ax2.set_xlabel('Nokta Sayısı (N) - Log Ölçek', fontsize=12, fontweight='bold')
        ax2.set_ylabel('Çalışma Süresi (saniye) - Log Ölçek', fontsize=12, fontweight='bold')
        ax2.set_title('Log Ölçek', fontsize=14, fontweight='bold')
        ax2.grid(True, alpha=0.3, linestyle='--', which='both')
        ax2.legend(fontsize=10)
        
        self.fig.suptitle('Kapalı Çevrim Algoritmaları Performans Analizi', 
                         fontsize=16, fontweight='bold')
        self.fig.tight_layout()
        self.canvas.draw()
        
        # İstatistikleri güncelle
        self.update_statistics()
    
    def update_statistics(self):
        """İstatistikleri hesapla ve göster"""
        self.stats_text.delete(1.0, tk.END)
        
        bf_valid_times = [t for t in self.brute_force_times if t is not None]
        gs_valid_times = [t for t in self.graham_scan_times if t is not None]
        
        stats = "=== PERFORMANS İSTATİSTİKLERİ ===\n\n"
        
        if bf_valid_times:
            stats += f"Brute Force:\n"
            stats += f"  Min: {min(bf_valid_times):.6f} s\n"
            stats += f"  Max: {max(bf_valid_times):.6f} s\n"
            stats += f"  Ort: {np.mean(bf_valid_times):.6f} s\n\n"
        
        if gs_valid_times:
            stats += f"Graham Scan:\n"
            stats += f"  Min: {min(gs_valid_times):.6f} s\n"
            stats += f"  Max: {max(gs_valid_times):.6f} s\n"
            stats += f"  Ort: {np.mean(gs_valid_times):.6f} s\n\n"
        
        if bf_valid_times and gs_valid_times:
            # Karşılaştırma
            min_len = min(len(bf_valid_times), len(gs_valid_times))
            speedups = [bf_valid_times[i] / gs_valid_times[i] for i in range(min_len)]
            stats += f"Hızlanma Oranları:\n"
            stats += f"  Min: {min(speedups):.2f}x\n"
            stats += f"  Max: {max(speedups):.2f}x\n"
            stats += f"  Ort: {np.mean(speedups):.2f}x\n"
        
        self.stats_text.insert(1.0, stats)
    
    def update_graphs(self):
        """Grafikleri güncelle"""
        if self.read_data():
            self.plot_graphs()
            messagebox.showinfo("Başarılı", "Grafikler güncellendi!")
    
    def reset_data(self):
        """Verileri sıfırla"""
        self.test_sizes = [10, 50, 100, 200, 500, 1000]
        self.brute_force_times = [0.0001, 0.0019, 0.0121, 0.0387, None, None]
        self.graham_scan_times = [0.000012, 0.000054, 0.000085, 0.000165, 0.000422, 0.000972]
        
        for i, row in enumerate(self.entries):
            row[0].delete(0, tk.END)
            row[0].insert(0, str(self.test_sizes[i]))
            
            row[1].delete(0, tk.END)
            bf_val = self.brute_force_times[i] if self.brute_force_times[i] is not None else ""
            row[1].insert(0, str(bf_val))
            
            row[2].delete(0, tk.END)
            row[2].insert(0, str(self.graham_scan_times[i]))
        
        self.plot_graphs()
        messagebox.showinfo("Başarılı", "Veriler sıfırlandı!")
    
    def save_graphs(self):
        """Grafikleri kaydet"""
        filename = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[("PNG dosyası", "*.png"), ("Tüm dosyalar", "*.*")]
        )
        if filename:
            self.fig.savefig(filename, dpi=300, bbox_inches='tight')
            messagebox.showinfo("Başarılı", f"Grafikler kaydedildi:\n{filename}")

def main():
    root = tk.Tk()
    app = PerformanceAnalysisGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()