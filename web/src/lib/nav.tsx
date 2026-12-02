import { Link, useLocation, useNavigate, type LinkProps } from "react-router-dom";

/*
 * The assumption settings live in the query string (so a configuration can be shared as a
 * link). Internal navigation must carry that query string along, or every in-page link
 * would silently reset the assumptions to their defaults.
 */

/** Internal link to a path that keeps the current assumption settings. */
export function KeepLink({ to, ...rest }: Omit<LinkProps, "to"> & { to: string }) {
  const { search } = useLocation();
  return <Link to={{ pathname: to, search }} {...rest} />;
}

/** Programmatic navigation to a path that keeps the current assumption settings. */
export function useKeepNavigate() {
  const navigate = useNavigate();
  const { search } = useLocation();
  return (to: string) => navigate({ pathname: to, search });
}
