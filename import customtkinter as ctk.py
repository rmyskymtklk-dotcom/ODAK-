import customtkinter as ctk


BG_COLOR = "#1B4D3E"  
CARD_COLOR = "#2A5F4E" 
ACCENT_COLOR = "#4CAF50" 
BUBBLE_COLOR = "#C8E6C9" 

class OrtakHedefApp(ctk.CTk):
    def __init__(self): 
        super().__init__() 

        self.title("Garanti BBVA - ODAK HESAPTA")
        self.geometry("500x750")
        self.configure(fg_color=BG_COLOR)

    
        self.menu_button = ctk.CTkButton(
            master=self,
            text="☰", 
            width=40,
            height=40,
            font=("Arial", 25),
            fg_color="transparent", 
            hover_color="#265a45", 
            text_color="white",
            command=self.menu_fonksiyonu
        )
        self.menu_button.place(relx=0.98, rely=0.01, anchor="ne")

      
        ctk.CTkLabel(self, text="ODAK HESAPTA: TATİL FONU", 
                     font=("Arial", 18, "bold"), text_color="white").pack(pady=(25, 5))

        self.progress = ctk.CTkProgressBar(self, orientation="horizontal", progress_color=ACCENT_COLOR, height=12)
        self.progress.set(0.80) 
        self.progress.pack(pady=5, padx=60, fill="x")
        ctk.CTkLabel(self, text="%80 Tamamlandı (8000/10000)", font=("Arial", 11), text_color="#A5D6A7").pack()

       
        self.main_container = ctk.CTkFrame(self, fg_color="transparent")
        self.main_container.pack(pady=15, padx=25, fill="x")

        
        self.tabview = ctk.CTkTabview(self.main_container, width=300, height=250, 
                                      fg_color=CARD_COLOR, segmented_button_selected_color=ACCENT_COLOR)
        self.tabview.pack(side="left", padx=(0, 10), anchor="n")

        self.tabview.add("Günlük")
        self.tabview.add("Haftalık")
        self.tabview.add("Aylık")

        self.populate_tab("Günlük", [("Ali", "100TL"), ("Ayşe", "80TL"), ("Can", "50TL"), ("Leyla", "40TL"), ("Mert", "30TL") ])
        self.populate_tab("Haftalık", [("Ayşe", "400TL"), ("Can", "320TL"), ("Ali", "115TL"), ("Leyla", "100TL"), ("Mert", "90TL")])
        self.populate_tab("Aylık", [("Ayşe", "2000TL"), ("Can", "1850TL"),("Ali", "1250TL"), ("Leyla", "1200TL"), ("Mert", "1110TL")])

      
        self.leader_frame = ctk.CTkFrame(self.main_container, fg_color="#D1E8E2", corner_radius=12, width=180)
        self.leader_frame.pack(side="right", anchor="n", padx=7, pady=5)
        
        ctk.CTkLabel(self.leader_frame, text="🏆 Liderler", text_color="#1B4D3E", font=("Arial", 12, "bold")).pack(pady=8, padx=15)
        ctk.CTkLabel(self.leader_frame, text="Ayşe: 3800TL", text_color="black").pack(padx=10, pady=2)
        ctk.CTkLabel(self.leader_frame, text="Ali: 2650TL", text_color="black").pack(padx=10, pady=2)
        ctk.CTkLabel(self.leader_frame, text="Can: 1550TL", text_color="black").pack(padx=10, pady=(2, 10))

        self.ai_container = ctk.CTkFrame(self, fg_color="transparent")
        self.ai_container.pack(pady=20, padx=20, fill="x")

        self.robot_label = ctk.CTkLabel(self.ai_container, text="🤖", font=("Arial", 45))
        self.robot_label.pack(side="left", padx=(0, 10), anchor="s") 

        self.ai_bubble = ctk.CTkFrame(self.ai_container, fg_color=BUBBLE_COLOR, corner_radius=15)
        self.ai_bubble.pack(side="left", fill="both", expand=True)

      
        ctk.CTkLabel(self.ai_bubble, text="AI KOÇ MESAJI:", 
                     text_color="#1B5E20", font=("Arial", 20, "bold")).pack(pady=(10, 0), padx=15, anchor="w")

        ai_msg = "Mevcut hızla hedefe 60 gün sonra ulaşacaksınız.\nKişi başı +50TL ile süreyi 10 gün kısaltabilirsiniz!"
        self.msg_label = ctk.CTkLabel(self.ai_bubble, text=ai_msg, text_color="#1B5E20", 
                                      justify="left", font=("Arial", 13), wraplength=300)
        self.msg_label.pack(pady=(5, 10), padx=15, anchor="w")

        
        self.btn = ctk.CTkButton(self, text="PARA KATKISI YAP", fg_color="#2E7D32", 
                                 hover_color="#1B5E20", height=50, font=("Arial", 14, "bold"))
        self.btn.pack(pady=20, padx=60, fill="x")

    def populate_tab(self, tab_name, data):
        for name, amount in data:
            row = ctk.CTkFrame(self.tabview.tab(tab_name), fg_color="transparent")
            row.pack(fill="x", pady=2)
            ctk.CTkLabel(row, text=f"• {name}", text_color="white").pack(side="left", padx=5)
            ctk.CTkLabel(row, text=amount, text_color=ACCENT_COLOR).pack(side="right", padx=5)

    def menu_fonksiyonu(self):
        print("Kategori menüsü açıldı!")
        

if __name__ == "__main__":
    app = OrtakHedefApp()
    app.mainloop()