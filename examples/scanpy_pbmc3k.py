import scanpy as sc


def main():
    # 加载真实的人类外周血单细胞数据
    adata = sc.datasets.pbmc3k()

    # 查看细胞 × 基因矩阵的尺寸
    print(adata.shape)

    # 查看前 5 个细胞、前 10 个基因的表达数据
    print(adata.X[:5, :10].toarray())

    # 细胞相关信息
    print(adata.obs.head())

    # 基因相关信息
    print(adata.var.head())


if __name__ == "__main__":
    main()
