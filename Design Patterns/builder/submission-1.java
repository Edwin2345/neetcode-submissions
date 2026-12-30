//Builder: allows for compelx, step by step object creation

//1. data object with private immutable fields: thread safe
//   protected constructor passes in builder object
class Meal {
    private final double cost;
    private final boolean takeOut;
    private final String main;
    private final String drink;

    protected Meal(MealBuilder mb){
        this.cost = mb.getCost();
        this.takeOut = mb.getTakeOut();
        this.main = mb.getMain();
        this.drink = mb.getDrink();
    }

    double getCost() {return this.cost;}
    boolean getTakeOut() {return this.takeOut;}
    String getMain() {return this.main;}
    String getDrink() {return this.drink;}
}

//NOTE: PROBABLY MAKES MORE SENSE TO MAKE BUILDER NESTED STATIC CLASS INSIDE MEAL

// 2. builder with duplicated privat member variables and addMmebr fucntion that reutn this for chainign
class MealBuilder {
    private double cost;
    private boolean takeOut;
    private String main;
    private String drink;

    double getCost() {return this.cost;}
    boolean getTakeOut() {return this.takeOut;}
    String getMain() {return this.main;}
    String getDrink() {return this.drink;}

    public MealBuilder(){
        this.cost = 0.00;
        this.takeOut = false;
        this.main = "";
        this.drink = "";
    }

    public MealBuilder addCost(double cost){
        this.cost = cost;
        return this;
    }

    public MealBuilder addTakeOut(boolean isTakeOut){
        this.takeOut = isTakeOut;
        return this;
    }

    public MealBuilder addMainCourse(String main){
        this.main = main;
        return this;
    }

    public MealBuilder addDrink(String drink){
        this.drink = drink;
        return this;
    }

    Meal build() {
       //null validation here to ensure eveything is set
       return new Meal(this);
    }
}
