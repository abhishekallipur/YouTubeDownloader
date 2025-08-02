def reveiceurl()-> None:
  urlrec = input("Enter the URL: ")
  return urlrec
def saveurl(url:str)-> None:
  with open("url.txt", "a") as file:
    file.write(url + "\n")
    print(f"URL '{url}' saved successfully.")
def main():
    try:
        url = reveiceurl()
        saveurl(url)
    except Exception as e:
        print(f"An error occurred: {e}")
main()