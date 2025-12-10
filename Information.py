
import os
import tkinter as tk
import numpy as np
from tkinter import Frame, PhotoImage
from Explainability import explainability
from PIL import Image, ImageTk
from tkinter import ttk
from Prueba.src import global_variables as gv
import webbrowser
import sys
#import webview
from tkinterweb import HtmlFrame
from omnixai.visualization.dashboard import Dashboard
import threading
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from tkinter import messagebox



class information: #NEW LUCIA
 
    def __init__(self, directory, **kwargs):
        self.directory = directory
        self.variable=0              
   
    def info_ini(self):        
        self.root = tk.Tk()
        self.root.title("Information window")
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        self.x_new_right = tk.StringVar()
        self.y_new_right = tk.StringVar()
        self.z_new_right = tk.StringVar()        
        self.x_new_left = tk.StringVar()
        self.y_new_left = tk.StringVar()
        self.z_new_left = tk.StringVar()    
        self.obs_left=[]
        self.obs_right=[]      
        self.variable=0  

    def info(self):     
        self.show_information_window()

    def get_values(self):
        return self.x_new.get(), self.y_new.get(), self.z_new.get()

    def guardar_estado_right(self):
        #x_value, y_value, z_value = self.get_values()
        x_value = self.x_new_right.get()
        self.root.quit()
        self.variable=0
        print("XXXXXXXXXXXXXXXXXXXXXXXXXXX")
        #print(f'x_new: {x_value}, y_new: {y_value}, z_new: {z_value}')

        # Llamar a la función updateState con los valores introducidos
        #self.updatePosition(x_value, y_value, z_value)
    def guardar_estado_left(self):
        #x_value, y_value, z_value = self.get_values()
        x_value = self.x_new_left.get()
        self.root.quit()      
        self.variable=0  
        print("XXXXXXXXXXXXXXXXXXXXXXXXXXX")
        #print(f'x_new: {x_value}, y_new: {y_value}, z_new: {z_value}')

        # Llamar a la función updateState con los valores introducidos
        #self.updatePosition(x_value, y_value, z_value)


    def show_shap_left(self):
        shap_window = tk.Toplevel()
        shap_window.title("SHAP Image")
        shap_window.configure(background="#A09DE5")

        shap_image = tk.PhotoImage(file=gv.path_image_shap_dron1)
        label_shap_image = tk.Label(shap_window, image=shap_image, bg="#A09DE5")
        label_shap_image.photo = shap_image
        label_shap_image.pack(padx=10, pady=10)


    def show_shap_right(self):
        shap_window = tk.Toplevel()
        shap_window.title("SHAP Image")
        shap_window.configure(background="#A09DE5")

        shap_image = tk.PhotoImage(file=gv.path_image_shap_dron2)
        label_shap_image = tk.Label(shap_window, image=shap_image, bg="#A09DE5")
        label_shap_image.photo = shap_image
        label_shap_image.pack(padx=10, pady=10)

    

    def show_lime_left(self):
   
        reduction_factor = 2

        shap_window = tk.Toplevel()
        shap_window.title("LIME Image")
        shap_window.configure(background="#A09DE5")

        # create an horizontal frame
        image_frame = tk.Frame(shap_window, bg="#A09DE5")
        image_frame.pack()

        # list of immages paths
        image_paths = [gv.path_image_lime_dron1_action0,
                    gv.path_image_lime_dron1_action1,
                    gv.path_image_lime_dron1_action2,
                    gv.path_image_lime_dron1_action3]


        # load and show images
        for image_path in image_paths:
            shap_image = tk.PhotoImage(file=image_path)
            shap_image = shap_image.subsample(reduction_factor, reduction_factor)
            label_shap_image = tk.Label(image_frame, image=shap_image, bg="#A09DE5")
            label_shap_image.photo = shap_image
            label_shap_image.pack(side=tk.LEFT, padx=10, pady=10)

        # # TEST
        # print("The action 0 for dron 1 is:" + str(gv.path_image_lime_dron1_action0))
        # print("The action 1 for dron 1 is:" + str(gv.path_image_lime_dron1_action1))
        # print("The action 2 for dron 1 is:" + str(gv.path_image_lime_dron1_action2))
        # print("The action 3 for dron 1 is:" + str(gv.path_image_lime_dron1_action3))

    def show_lime_right(self):
        reduction_factor = 2

        shap_window = tk.Toplevel()
        shap_window.title("LIME Image")
        shap_window.configure(background="#A09DE5")


        image_frame = tk.Frame(shap_window, bg="#A09DE5")
        image_frame.pack()

        image_paths = [gv.path_image_lime_dron2_action0,
                    gv.path_image_lime_dron2_action1,
                    gv.path_image_lime_dron2_action2,
                    gv.path_image_lime_dron2_action3]

        for image_path in image_paths:
            shap_image = tk.PhotoImage(file=image_path)
            shap_image = shap_image.subsample(reduction_factor, reduction_factor)
            label_shap_image = tk.Label(image_frame, image=shap_image, bg="#A09DE5")
            label_shap_image.photo = shap_image
            label_shap_image.pack(side=tk.LEFT, padx=10, pady=10)


        # # TEST
        # print("The action 0 for dron 2 is:" + str(gv.path_image_lime_dron2_action0))
        # print("The action 1 for dron 2 is:" + str(gv.path_image_lime_dron2_action1))
        # print("The action 2 for dron 2 is:" + str(gv.path_image_lime_dron2_action2))
        # print("The action 3 for dron 2 is:" + str(gv.path_image_lime_dron2_action3))
    
    def show_violin_right(self):
        shap_window = tk.Toplevel()
        shap_window.title("Violin Plot")
        shap_window.configure(background="#A09DE5")

        shap_image = tk.PhotoImage(file=gv.path_image_shap_dron2_experimento)
        label_shap_image = tk.Label(shap_window, image=shap_image, bg="#A09DE5")
        label_shap_image.photo = shap_image
        label_shap_image.pack(padx=10, pady=10)
        print(gv.path_image_shap_dron2_experimento)


    def show_violin_left(self):
        shap_window = tk.Toplevel()
        shap_window.title("Violin Plot")
        shap_window.configure(background="#A09DE5")

        shap_image = tk.PhotoImage(file=gv.path_image_shap_dron1_experimento)
        label_shap_image = tk.Label(shap_window, image=shap_image, bg="#A09DE5")
        label_shap_image.photo = shap_image
        label_shap_image.pack(padx=10, pady=10)
        print(gv.path_image_shap_dron1_experimento)

    
    def show_force_right(self):
        prueba = "explorer.exe .\\\\" +gv.path_image_shap_dron2_prueba.replace("/","\\\\")
        print(prueba)
        os.system(prueba)

    def show_force_left(self):
        prueba = "explorer.exe .\\\\" +gv.path_image_shap_dron1_prueba.replace("/","\\\\")
        print(prueba)
        os.system(prueba)

    def dashboard_derecha(self):
        def mostrar_dashboard():
            dashboard = Dashboard(
                instances=gv.omnixai_things[0][1],
                local_explanations=gv.omnixai_things[0][0],
            )
            dashboard.show()

        threading.Thread(target=mostrar_dashboard, daemon=True).start()
        threading.Timer(1.0, lambda: webbrowser.open("http://127.0.0.1:8050")).start()

    def instrucciones_dashboard(self):
        ruta = "/mnt/c/Users/diego/PruebaCompleta_v47_Ngroups_obs/PruebaCompleta/Prueba/instrucciones_omnixai.txt"

        # ruta=os.getcwd()
        # print(ruta)
        try:
            with open(ruta, 'r', encoding='utf-8') as archivo:
                contenido = archivo.read()
                # print(contenido)
                # Crear una nueva ventana para mostrar el contenido
                ventana_txt = tk.Toplevel()
                ventana_txt.title("INSTRUCCIONES DASHBOARD")

                # Crear un widget Text para mostrar el contenido
                text_widget = tk.Text(ventana_txt, wrap="word", width=80, height=25)
                text_widget.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

                # Insertar el contenido del archivo
                text_widget.insert(tk.END, contenido)


        except FileNotFoundError:
            messagebox.showerror("Error", "No se encontró 'archivo.txt'.")


    def dashboard_izquierda(self):
        
        dashboard = Dashboard(
        instances=gv.omnixai_things[1][1],
        local_explanations=gv.omnixai_things[1][0],
        )
        dashboard.show()
        #webbrowser.open("http://127.0.0.1:8050")



    def on_closing(self):
            self.variable=0  

    def show_information_window(self):
        #root = tk.Tk()        

        def dron_section(frame, title, image_path, image_obs,x,y,z):

            # agent title
            label_title_dron = tk.Label(frame, text=title, font=("Quicksand", 16,"bold"), fg="black",bg="#FFF8DC")
            label_title_dron.pack(pady=10)

            #agents image------------------------------------------------------------------------------------------------------------------------------------
            imagen_dron = PhotoImage(file=image_path)
            print(imagen_dron)
            label_imagen_dron = tk.Label(frame, image=imagen_dron,bg="#FFF8DC")
            label_imagen_dron.photo = imagen_dron
            label_imagen_dron.pack(pady=10)

            # coordinates inputs -------------------------------------------------------------------------------------------------------------------------------
            marco_inputs = ttk.Frame(frame, padding=(10, 10), relief="raised", borderwidth=2)
            marco_inputs.pack(pady=10)

            label_x_dron = tk.Label(marco_inputs, text="Introduce new X component:", bg="lightgray")
            label_x_dron.grid(row=0, column=0, padx=5, pady=5)

            entry_x_dron = ttk.Entry(marco_inputs, textvariable=x)
            entry_x_dron.grid(row=0, column=1, padx=5, pady=5)

            label_y_dron = tk.Label(marco_inputs, text="Introduce new Y component:", bg="lightgray")
            label_y_dron.grid(row=1, column=0, padx=5, pady=5)

            entry_y_dron = ttk.Entry(marco_inputs, textvariable=y)
            entry_y_dron.grid(row=1, column=1, padx=5, pady=5)

            label_z_dron = tk.Label(marco_inputs, text="Introduce new Z component:", bg="lightgray")
            label_z_dron.grid(row=2, column=0, padx=5, pady=5)

            entry_z_dron = ttk.Entry(marco_inputs, textvariable=z)
            entry_z_dron.grid(row=2, column=1, padx=5, pady=5)

            # observation ------------------------------------------------------------------------------------------------------------------------------------
            
            
            label_title_obs = tk.Label(frame, text="Observation", font=("Arial", 16,"underline"), fg="black",bg="#FFF8DC")
            label_title_obs.pack(pady=10)
            style = ttk.Style()
            style.configure("EstiloFrame.TFrame", background="#995E1C", borderwidth=0, padding=0)
            marco_imagen = ttk.Frame(frame, relief="ridge", style="EstiloFrame.TFrame")
            marco_imagen.pack(pady=10)

            img = Image.fromarray(image_obs)
            img2 = img.resize((150, 150))
            img3 = ImageTk.PhotoImage(image=img2)

            label_imagen_obs = tk.Label(marco_imagen, image=img3)
            label_imagen_obs.photo = img3
            label_imagen_obs.pack(padx=10, pady=10)

       
        # Right
        frame_right = tk.Frame(self.root, bg="#FFF8DC")
        frame_right.pack(side="right", fill="both", expand=True)
        dron_section(frame_right, "Drone 2", os.path.join("Prueba", "img", "dron.png"), self.obs_right, self.x_new_right, self.y_new_right, self.z_new_right)

        # Left
        frame_left = tk.Frame(self.root, bg="#FFF8DC")
        frame_left.pack(side="left", fill="both", expand=True)
        dron_section(frame_left, "Drone 1", os.path.join("Prueba", "img", "dron1.png"), self.obs_left, self.x_new_left, self.y_new_left, self.z_new_left)
        
        # buttons for shap--------------------------------------------------------------------------------------------------------------------------------------------------------
        style = ttk.Style()
        style.configure("EstiloBoton.TButton", foreground="black", background="white", font=("Arial", 10, "bold"), relief="raised", borderwidth=4)
        button_SHAP_left = ttk.Button(frame_left, text="Omnixai", command=self.instrucciones_dashboard, style="EstiloBoton.TButton")
        button_SHAP_left.pack(pady=10)
                
        style = ttk.Style()
        style.configure("EstiloBoton.TButton", foreground="black", background="white", font=("Arial", 10, "bold"), relief="raised", borderwidth=4)
        button_SHAP_right = ttk.Button(frame_right, text="Omnixai", command=self.instrucciones_dashboard, style="EstiloBoton.TButton")
        button_SHAP_right.pack(pady=10)
        
        style = ttk.Style()
        style.configure("EstiloBoton.TButton", foreground="black", background="white", font=("Arial", 10, "bold"), relief="raised", borderwidth=4)
        button_LIME_right = ttk.Button(frame_right, text="LIME", command=self.show_lime_right, style="EstiloBoton.TButton")
        button_LIME_right.pack(pady=10)

        style = ttk.Style()
        style.configure("EstiloCombo.TCombobox", foreground="black", background="white", font=("Arial", 10, "bold"), relief="raised", borderwidth=2)
        combo_shap_derecha = ttk.Combobox(frame_right,style="EstiloCombo.TCombobox",state='readonly')
        combo_shap_derecha.set('ELIGE EL GRÁFICO DE SHAP')
        combo_shap_derecha['values']=['Image Plot','Violin Plot','Force Plot']
        combo_shap_derecha.pack(pady=10)

        def grafico_shap_derecha(event=None):
            if combo_shap_derecha.get()=='Image Plot':
                self.show_shap_right()
            elif combo_shap_derecha.get()=='Violin Plot':
                self.show_violin_right()
                #print(len(omnixai_things))
            elif combo_shap_derecha.get()=='Force Plot':
                self.show_force_right()
            #en los pass irá la llamada a la función del plot correspondiente
               
        combo_shap_derecha.bind("<<ComboboxSelected>>",grafico_shap_derecha)

        
        # buttons for lime--------------------------------------------------------------------------------------------------------------------------------------------------------
        style = ttk.Style()
        style.configure("EstiloBoton.TButton", foreground="black", background="white", font=("Arial", 10, "bold"), relief="raised", borderwidth=4)
        button_LIME_left = ttk.Button(frame_left, text="LIME", command=self.show_lime_left, style="EstiloBoton.TButton")
        button_LIME_left.pack(pady=10)
                

        style = ttk.Style()
        style.configure("EstiloCombo.TCombobox", foreground="black", background="white", font=("Arial", 10, "bold"), relief="raised", borderwidth=2)
        combo_shap_izquierda = ttk.Combobox(frame_left,style="EstiloCombo.TCombobox",state='readonly')
        combo_shap_izquierda.set('ELIGE EL GRÁFICO DE SHAP')
        combo_shap_izquierda['values']=['Image Plot','Violin Plot','Force Plot']
        combo_shap_izquierda.pack(pady=10)

        def grafico_shap_izquierda(event=None):
            if combo_shap_izquierda.get()=='Image Plot':
                self.show_shap_left()
            elif combo_shap_izquierda.get()=='Violin Plot':
                self.show_violin_left()
            elif combo_shap_izquierda.get()=='Force Plot':
                self.show_force_left()

        combo_shap_izquierda.bind("<<ComboboxSelected>>",grafico_shap_izquierda)




        # buttons for save coordinates --------------------------------------------------------------------------------------------------------------------------------------------
        # style = ttk.Style()
        # style.configure("EstiloBoton.TButton", foreground="black", background="white", font=("Arial", 10, "bold"), relief="raised", borderwidth=4)

        # boton_guardar_estado_right = ttk.Button(frame_right, text="Save state", command=self.guardar_estado_right, style="EstiloBoton.TButton")
        # boton_guardar_estado_right.pack(pady=10)

        # boton_guardar_estado_left = ttk.Button(frame_left, text="Save state", command=self.guardar_estado_left, style="EstiloBoton.TButton")
        # boton_guardar_estado_left.pack(pady=10)

        self.variable=1

        #self.root.mainloop()

        while self.variable:
            self.root.update()
            
        # #self.root.quit()
        self.root.destroy()

