static class Singleton {
    //private instance variable and value variable (to store string)
    private static Singleton instance;
    private String value;

    //Private constructor, shouldind be instatiated
    private Singleton(){}

    //method to get the single instance or instatiate if thee is none
    public static Singleton getInstance(){
        if(instance == null){
           instance = new Singleton();
        }
        return instance;
    }

    //method to get and set values
    public void setValue(String val){
        instance.value = val;
    }

    public String getValue(){
        return instance.value;
    }
}
