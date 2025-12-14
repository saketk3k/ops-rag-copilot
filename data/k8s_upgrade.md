# Kubernetes Cluster Upgrade
**Tags:** k8s, upgrade, control-plane

## Prerequisities
- Ensure backups of etcd are complete.
- Check current version: `kubectl version`.

## Steps
1. Drain the node: `kubectl drain <node-name> --ignore-daemonsets`.
2. Upgrade kubeadm: `apt-get install -y kubeadm=1.28.0-00`.
3. Apply plan: `kubeadm upgrade apply v1.28.0`.
4. Upgrade kubelet and kubectl.
5. Uncordon the node: `kubectl uncordon <node-name>`.

## Troubleshooting
If pods stay pending, check CNI plugin logs: `kubectl logs -n kube-system -l k8s-app=calico-node`.
