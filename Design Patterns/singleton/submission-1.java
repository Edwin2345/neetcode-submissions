static class Singleton {
    private String value;
    private static Singleton instance;

    //Private constructor as callers should use getInstance
    private Singleton(){
        this.value = null;
    }

    public static Singleton getInstance(){
        if(instance == null){
          instance = new Singleton(); 
        }
        return instance;
    }

    public String getValue(){
        return instance.value;
    }

    public void setValue(String value){
        instance.value = value;
    }
    
}
