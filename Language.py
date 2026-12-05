from tkinter import Entry, Label ,Tk , Button, StringVar

window = Tk()
window.title("Hausa Dictionary")
window.geometry("500x250")

hausa_dictionary  ={
    "zo" : "come",
    "je" : "go",
    "ci" : "eat"
    
}
def search_word(word):
 word = word.strip().lower()
 translation = hausa_dictionary.get(word,"Word not found")
 result.set(translation)

entry = Entry(window)
entry.pack(pady=10)

result = StringVar()
result_label = (
    Label(window, textvariable = result)    
)

result_label.pack(pady=10)

button = Button (window,
                text= "translate",
                command =lambda:
                    search_word(entry.get())
                ) 
button.pack(pady=10)
window.mainloop()



