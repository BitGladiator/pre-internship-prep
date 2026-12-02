import java.util.LinkedHashMap;
import java.util.Map;


public class LRUCache<K, V> extends LinkedHashMap<K, V> {

    private final int capacity;

    public LRUCache(int capacity) {
        super(16, 0.75f, true);

        if (capacity <= 0) {
            throw new IllegalArgumentException("Capacity must be positive");
        }

        this.capacity = capacity;
    }

    @Override
    protected boolean removeEldestEntry(Map.Entry<K, V> eldest) {
        return size() > capacity;
    }

    public static void main(String[] args) {
        LRUCache<Integer, String> cache = new LRUCache<>(3);

        cache.put(1, "A");
        cache.put(2, "B");
        cache.put(3, "C");
        System.out.println("After inserting 1, 2, 3: " + cache);
        cache.get(1);
        System.out.println("After accessing key 1:   " + cache);
        cache.put(4, "D");
        System.out.println("After inserting key 4:   " + cache);
        System.out.println("Value for key 1: " + cache.get(1));
        System.out.println("Value for key 2: " + cache.get(2));
    }
}
