class PIDController:
    def __init__(self, Kp=1.0, Ki=0.0, Kd=0.0, setpoint=0.0, dt=0.1):
        self.Kp = Kp
        self.Ki = Ki
        self.Kd = Kd
        self.setpoint = setpoint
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
        error = self.setpoint - feedback
        self.integral += error * self.dt
        derivative = (error - self.previous_error) / self.dt

        # PID equation
        output = self.Kp * error + self.Ki * self.integral + self.Kd * derivative

        # save state
        self.previous_error = error
        return output
