static class Singleton {
    private static Singleton instance;
    private String value;

    //private constructor --> only to be called by getInstance funciton
    private Singleton(){}

    public static Singleton getInstance(){
        if(instance == null){
           instance = new Singleton(); 
        }
        return instance;
    }

    //member functions for actual singleton instance
    public String getValue(){
        return this.value;
    }

    public void setValue(String value){
        this.value = value;
    }
   
    
}
