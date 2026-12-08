class Nodo(object):
    def __init__(self,key=0,value=0):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None


class LRUCache(object):

    def __init__(self, capacity):
        """
        :type capacity: int
        """
        self.cap = capacity
        self.mapa = {}
        self.head = Nodo()
        self.tail = Nodo()
        self.head.next = self.tail
        self.tail.next = self.head

    def _quitar(self, nodo):
        nodo.prev.next = nodo.next
        nodo.next.prev = nodo.prev

    def _delante(self, nodo):
        nodo.prev = self.head
        nodo.next = self.head.next
        self.head.next.prev = nodo
        self.head.next = nodo

    def get(self, key):
        """
        :type key: int
        :rtype: int
        """
        if key in self.mapa:
            nodo = self.mapa[key]
            self._quitar(nodo)
            self._delante(nodo)
            return nodo.value
        else:
            return -1
        

    def put(self, key, value):
        """
        :type key: int
        :type value: int
        :rtype: None
        """
        if key in self.mapa:
            nodo = self.mapa[key]
            nodo.value = value
            self._quitar(nodo)
            self._delante(nodo)
            return
        
        if len(self.mapa) == self.cap:
            lru = self.tail.prev
            self._quitar(lru)
            del self.mapa[lru.key]

        nodo = Nodo(key,value)
        self.mapa[key] = nodo
        self._delante(nodo)



            
        


# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)