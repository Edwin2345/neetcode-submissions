//Adapter: create a wrapper class C to make A compatible with methods that expect B

//basically make wrapper class that takes in A and is a subclass of B,
// and have mthods on C that make public api of A usable in methods that expect B
class SquareHole {
    private double sideLength;

    public SquareHole(double sideLength) {
        this.sideLength = sideLength;
    }

    public boolean canFit(Square square) {
        return this.sideLength >= square.getSideLength();
    }
}

class Square {
    private double sideLength;

    public Square() {}
    public Square(double sideLength) {
        this.sideLength = sideLength;
    }

    public double getSideLength() {
        return this.sideLength;
    }
}

class Circle {
    private double radius;

    public Circle(double radius) {
        this.radius = radius;
    }

    public double getRadius() {
        return this.radius;
    }
}

class CircleToSquareAdapter extends Square {
    private Circle circle;

    public CircleToSquareAdapter(Circle circle) {
      // Write your code here
      this.circle = circle;
    }

    @Override
    public double getSideLength() {
      //side lenght of a circle can treated as its diameter
      return this.circle.getRadius() * 2;
    }
}
