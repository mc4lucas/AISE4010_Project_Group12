# Presets
columns = 3


def generate_GUI():

    import customtkinter as ctk #library for GUI
    import openData as openData #library to read data
    import importlib #library to reload modules

    importlib.reload(openData) # Reload openData to ensure changes are reflected
    
    # Set theme and appearance
    ctk.set_appearance_mode("System")
    ctk.set_default_color_theme("blue")

    # Setup the container
    app = ctk.CTk()
    app.title("AISE 4010A - Project Hub")
    app.geometry("1920x1080")
    app.configure(fg_color="white") # Set background color to black

    # Configure grid sizing
    for i in range(columns):
         app.grid_columnconfigure(i, weight=1) # Set column weight for resizing

    app.grid_rowconfigure(1, weight=1) # Set row weight for resizing


    # region GUI Elements within this range


    loadDataButton = ctk.CTkButton( # Button to run the read data function
        app,
        text="Load Data",
        width = 200,
        height = 50,
        fg_color = "blue",
        command = lambda: openData.read_data(log)
    )

    loadDataButton.grid(row=0, column=0, padx=20, pady=20) # Place button in window 


    # region Sensor Selection

    # Selector for the sensor we want to view with the .head command
    sensorDropdown = ctk.CTkComboBox(
         app,
         values = [f"Sensor_{i}" for i in range(1, 171)]
    )
    sensorDropdown.grid(row=0, column=1, padx=20, pady=20) # Place dropdown in window


    sensorDropdownButton = ctk.CTkButton( # Button to run the print_Head function for the selected sensor
        app,
        text="View Sensor Data",
        width = 200,
        height = 50,
        fg_color = "blue",
        command = lambda: openData.print_Head(int(sensorDropdown.get().split("_")[1]) -1, log) # Get the selected sensor number from the dropdown and pass it to the print_Head function
    )
    sensorDropdownButton.grid(row=0, column=2, padx=20, pady=20) # Place button in window

    # endregion


    outputBox = ctk.CTkTextbox(
        app,
        font=("Consolas", 12),
        width = 400,
        height = 300,
    )

    outputBox.grid(
         row=2,
         column=0,
         columnspan=columns,
         sticky="ew",
         padx=5,
         pady=5
         ) # Place output box in window
    

    # endregion


    # region Functions

    def on_Close():
        app.destroy() #destroy the application window
    
    app.protocol("WM_DELETE_WINDOW", lambda: on_Close()) #bind close event to on_Close function

    def log(message):
            outputBox.insert("end", message + "\n") # Insert message into output box
            outputBox.see("end") # Scroll to the end of the text box

    # endregion


    # Final Generation
    app.mainloop()

    # Executes after the GUI is closed
    print("GUI Closed")






