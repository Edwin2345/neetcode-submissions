// VF --> interface that has createVhicle mehtod
// V --> abstract class with  getType 
// VT --> enum of car truck bike
enum VehicleType{
    Car, Bike, Truck;
}

interface VehicleFactory{
    Vehicle createVehicle();
}

public class Vehicle{
    private VehicleType type;
    public Vehicle(VehicleType type){
        this.type = type;
    }

    public String getType(){
        return type.name();
    }
}

public class CarFactory implements VehicleFactory{
    @Override
    public Vehicle createVehicle(){
        return new Vehicle(VehicleType.Car);
    }
}

public class TruckFactory implements VehicleFactory{
    @Override
    public Vehicle createVehicle(){
        return new Vehicle(VehicleType.Truck);
    }
}

public class BikeFactory implements VehicleFactory{
    @Override
    public Vehicle createVehicle(){
        return new Vehicle(VehicleType.Bike);
    }
}