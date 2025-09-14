import time
from PID import PIDController 

if __name__ == "__main__":
   # controller example
    pid = PIDController(Kp=1.2, Ki=1.4, Kd=0.05, setpoint=10, dt=0.1)
    # initializing feedback
    feedback = 0.0  
    print("Testing PID Controller:")
    # testing loop
    for step in range(150):
       
        control = pid.update(feedback)

       #updating feedback
        feedback = feedback + (control - feedback) * 0.1

       
        print(f"Step {step:02d} | Control Output: {control:.2f} | Feedback: {feedback:.2f}")

        time.sleep(0.1)
