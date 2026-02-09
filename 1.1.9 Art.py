import turtle as trtl
painter = trtl.Turtle()
painter.speed(0)
#Background

painter.penup()
painter.goto(300,280)
painter.fillcolor("lightyellow")
painter.begin_fill()
painter.pendown()
painter.circle(60)
painter.end_fill()

painter.penup()
painter.fillcolor("lightgreen")
painter.goto(-500,-420)
painter.begin_fill()
painter.pendown()
painter.forward(1000)
painter.left(90)
painter.forward(100)
painter.left(90)
painter.forward(1000)
painter.left(90)
painter.forward(100)
painter.end_fill()

######################################
# Left flower stem
painter.color("green")
painter.pensize(15)
painter.penup()
painter.goto(-300,-360)
painter.pendown()
painter.setheading(90)
painter.forward(100)
# Left flower leaf
painter.setheading(270)
painter.penup()
painter.goto(-300,-270)
painter.pendown()
painter.circle(20, 120, 20)
painter.setheading(90)
painter.penup()
painter.goto(-300,-270)
painter.pendown()
# Rest of left flower stem
painter.forward(60)
painter.setheading(0)

# Change pen to stamp
painter.penup()
painter.shape("circle")
painter.turtlesize(2)

# Draw flower
painter.color("mediumpurple")
painter.goto(-290,-170)

for petal in range(9):
  painter.right(40)
  painter.forward(30)
  painter.stamp()

# 2nd ring of left flower
painter.goto(-290,-185)
painter.color("thistle")
painter.pensize(3)

for petal in range(6):
  painter.right(60)
  painter.forward(30)
  painter.stamp()
  
# 3rd ring of leftflower
painter.goto(-335,-210)
painter.color("mediumpurple")
for petal in range(1):
  painter.right(360)
  painter.forward(30)
  painter.stamp()

###################################
# Right flower stem
painter.color("green")
painter.pensize(15)
painter.penup()
painter.goto(300,-360)
painter.pendown()
painter.setheading(90)
painter.forward(100)
# Right flower leaf
painter.setheading(270)
painter.penup()
painter.goto(300,-270)
painter.pendown()
painter.circle(20, 120, 20)
painter.setheading(90)
painter.penup()
painter.goto(300,-270)
painter.pendown()
# rest of right flower stem 
painter.forward(60)
painter.setheading(0)

# Change pen to stamp
painter.penup()
painter.shape("circle")
painter.turtlesize(2)

# Draw flower
painter.color("mediumpurple")
painter.goto(320,-170)

for petal in range(9):
  painter.right(40)
  painter.forward(30)
  painter.stamp()

# 2nd ring of right flower
painter.goto(320,-185)
painter.color("thistle")
painter.pensize(3)

for petal in range(6):
  painter.right(60)
  painter.forward(30)
  painter.stamp()
  
# 3rd ring of right flower
painter.goto(275,-210)
painter.color("mediumpurple")
for petal in range(1):
  painter.right(360)
  painter.forward(30)
  painter.stamp()

################################
# Middle flower stem
painter.goto(-100,-340)
painter.color("green")
painter.pensize(15)
painter.setheading(90)
painter.pendown()
painter.forward(120)

# Change pen
painter.penup()
painter.shape("circle")
painter.turtlesize(2)

# Draw flower
painter.goto(-125,-200)

for petal in range(6):
  painter.right(60)
  painter.forward(30)
  painter.color("mediumpurple")
  rem = petal % 2
  if (rem == 0):
    painter.color("moccasin")
  painter.stamp()
painter.goto(-100,-240)
for petal in range(1):
  painter.right(360)
  painter.forward(30)
  painter.color("lightyellow")
  painter.stamp()

# 2nd middle flower
painter.goto(100,-340)
painter.color("green")
painter.pensize(15)
painter.setheading(90)
painter.pendown()
painter.forward(120)

# Change pen
painter.penup()
painter.shape("circle")
painter.turtlesize(2)

# Draw flower
painter.goto(70,-200)

for petal in range(6):
  painter.right(60)
  painter.forward(30)
  painter.color("lightcoral")
  rem = petal % 2
  if (rem == 0):
    painter.color("moccasin")
  painter.stamp()
painter.goto(100,-240)
for petal in range(1):
  painter.right(360)
  painter.forward(30)
  painter.color("lightyellow")
  painter.stamp()


# create screen object and make it persist
wn = trtl.Screen()
wn.mainloop()

