static class Singleton {
    private static Singleton instance;
    private String value;

    //private constructor for singleton + get instance func
    private Singleton() {
        this.value = null;
    }

    public static Singleton getInstance() {
        if(instance == null){
           instance = new Singleton();
        }
        return instance;
    }

    //non static methods act on the singletons actual methods
    public String getValue() {
        return this.value;
    }

    public void setValue(String value) {
        this.value = value;
    }
    
}
