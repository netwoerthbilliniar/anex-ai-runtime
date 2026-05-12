import re
import matplotlib.pyplot as plt

def create_chart_from_input(message):
    numbers = list(map(int, re.findall(r'\d+', message)))
    
    if not numbers:
        return "No numbers found for chart."

    plt.plot(numbers, marker='o')
    plt.title("User Data Chart")
    plt.savefig("outputs/chart.png")
    plt.close()
    
    return f"Chart created with data: {numbers}"