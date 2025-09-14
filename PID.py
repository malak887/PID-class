class PIDController:
    def __init__(self, Kp=1.0, Ki=0.0, Kd=0.0, setpoint=0.0, dt=0.1):
        self.Kp = Kp #proportional gain
        self.Ki = Ki #integral gain
        self.Kd = Kd #derivative gain
        self.setpoint = setpoint # target
        self.dt = dt 

        # internal states
        self.previous_error = 0.0
        self.integral = 0.0

    def set_setpoint(self, setpoint):
        self.setpoint = setpoint

    def reset(self):
        self.previous_error = 0.0
        self.integral = 0.0

    def update(self, feedback):
        error = self.setpoint - feedback # calculate error , diffrence between the target and feedback
        self.integral += error * self.dt # multiplying error by the time , if the error continues to exist the integral will increase
        derivative = (error - self.previous_error) / self.dt  #rate of change of error

        # PID equation
        output = self.Kp * error + self.Ki * self.integral + self.Kd * derivative

        # save state
        self.previous_error = error
        return output
