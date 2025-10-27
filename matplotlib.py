import matplotlib.pyplot as plt
def make_hist(data, n_bins):
    plt.hist(data,bins=n_bins)
    plt.ylabel('counts')
    plt.title('height in inches')
    plt.show()
data=[4,8,5,3,2,6,7,5,8,4,8,2,]
n_bins=7
make_hist(data,n_bins)
