from mean_var_std import calculate
import json


if __name__ == '__main__':
    try:
        example_input = [0,1,2,3,4,5,6,7,8]
        output = calculate(example_input)
        print("✅ Output untuk input 0-8:")
        print(json.dumps(output, indent=2))
    except ValueError as e:
        print(f"❌ Error: {e}")
