// factory pattern: abstractions for products and factories that produce products (pull whats
// common)
//                  then create concrete implmentations for specific versions

enum VehicleType { Car, Truck, Bike }

interface VehicleFactory {
    Vehicle createVehicle();
}

abstract class Vehicle {
    protected final VehicleType vehicleType;
    
    protected Vehicle(VehicleType vehicleType) {
        this.vehicleType = vehicleType;
    }

    public String getType() {
        return vehicleType.name();
    }
}

class Car extends Vehicle {
    public Car() {
       super(VehicleType.Car);
    }
}

class Bike extends Vehicle {
    public Bike() {
       super(VehicleType.Bike);
    }
}

class Truck extends Vehicle {
    public Truck() {
       super(VehicleType.Truck);
    }
}

class CarFactory implements VehicleFactory {
    @Override
    public Vehicle createVehicle() {
        return new Car();
    }
}

class BikeFactory implements VehicleFactory {
    @Override
    public Vehicle createVehicle() {
        return new Bike();
    }
}

class TruckFactory implements VehicleFactory {
    @Override
    public Vehicle createVehicle() {
        return new Truck();
    }
}
