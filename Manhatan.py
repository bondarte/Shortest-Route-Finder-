import osmnx as ox
import matplotlib
matplotlib.use("Qt5Agg")
import matplotlib.pyplot as plt
import networkx as nx


place_name = "New York, USA"
output_dir = r"C:\Files\Tds"

g = ox.geocode("79th St Transverse, New York")

G = ox.graph.graph_from_point(g, dist = 1500, network_type= "drive")

fig, ax = ox.plot_graph(G, show=False, close=False)
fig.savefig("map.png")

print(len(G.nodes()))
print(len(G.edges()))

start = 42421772
end = 42430075

def FindRoute(currPoint, dictPrev):  #Only for DijkstraAlgorithm
    Route = [currPoint]
    a = currPoint
    while dictPrev[a] != None:
        Route.append(dictPrev[a])
        a = dictPrev[a]
    Route.reverse()
    return Route

def RouteCoordX(Route):
    RouteX = []
    for i in Route:
        RouteX.append(G.nodes[i]['x'])
    return RouteX
def RouteCoordY(Route):
    RouteY = []
    for i in Route:
        RouteY.append(G.nodes[i]['y'])
    return RouteY

def DijkstraAlgorithm(start, end):
    currentPoint = start
    unvisited = list(G.nodes)
    DictOfDist = {}

    for n in list(G.nodes):
        DictOfDist[n] = float("inf")
    DictOfDist[start] = 0
    Prev = {}
    for n in list(G.nodes):
        Prev[n] = None
    

    while True:
        edges = list(G.out_edges(currentPoint, data='length'))
        for i in range(len(edges)):
            leng = DictOfDist[currentPoint]
            leng = leng + edges[i][2]
            if leng < DictOfDist[edges[i][1]]:
                DictOfDist[edges[i][1]] = leng
                Prev[edges[i][1]] = currentPoint
        unvisited.remove(currentPoint)
        ArrForCurrentPoint = []
        for i in unvisited:
            ArrForCurrentPoint.append((DictOfDist[i], i))

        if not ArrForCurrentPoint:
            return None

        bestDist, bestNode = min(ArrForCurrentPoint)

        if bestDist == float("inf"):
            return None      
        if bestNode == end:
            r = FindRoute(end, Prev)
            # x = RouteCoordX(r)
            # y = RouteCoordY(r)
            # ax.plot(x,y)
            ox.plot_graph_route(G, r, route_color="r", route_linewidth=6, node_size=0, bgcolor="k",)
            return bestDist
        currentPoint = bestNode


print(DijkstraAlgorithm(start, end))
DijkstraAlgorithm(start, end)

plt.show()