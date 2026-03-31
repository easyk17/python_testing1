import asyncio

async def write_numbers(filename):
    file = open(filename, "w")
    for i in range(1,11):
        file.write(str(i) + "\n")
        await asyncio.sleep(1)
    
    file.close()
    print("Done:", filename)

async def main():
    await asyncio.gather(

        #write_numbers("C:\\Users\\easyk\\OneDrive\\Desktop\\Program Notes Learning\\Saurabh ji\\test.txt")
        write_numbers("C:\\Users\\easyk\\OneDrive\\Desktop\\Program Notes Learning\\Saurabh ji\\file1.txt"),
        write_numbers("C:\\Users\\easyk\\OneDrive\\Desktop\\Program Notes Learning\\Saurabh ji\\file2.txt"),
        write_numbers("C:\\Users\\easyk\\OneDrive\\Desktop\\Program Notes Learning\\Saurabh ji\\file3.txt")
    )
asyncio.run(main())
